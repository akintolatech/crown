import random
import uuid
from rest_framework import status
from .models import Profile
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.mail import send_mail
from .models import OTPVerification, User
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RequestOTPSerializer, VerifyOTPSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import ProfileSerializer



class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.profile

        serializer = ProfileSerializer(
            profile,
            context={'request': request}
        )

        return Response(serializer.data)


class RequestOTPView(APIView):
    def post(self, request):
        serializer = RequestOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        otp = OTPVerification.generate_otp()

        OTPVerification.objects.create(
            email=email,
            otp=otp
        )

        send_mail(
            'Your Login Code',
            f'Your OTP is {otp}',
            'noreply@streamapp.com',
            [email],
        )

        return Response({"message": "OTP sent"})


class VerifyOTPView(APIView):
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        otp_input = serializer.validated_data['otp']

        record = OTPVerification.objects.filter(
            email=email,
            otp=otp_input,
            is_used=False
        ).last()

        if not record or not record.is_valid():
            return Response(
                {"error": "Invalid or expired OTP"},
                status=status.HTTP_400_BAD_REQUEST
            )

        record.is_used = True
        record.save()

        user, created = User.objects.get_or_create(email=email)

        if not user.username:
            user.username = f"user_{uuid.uuid4().hex[:6]}"
            user.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })




@login_required()
def landing(request):
    return render(
        request,
        'account/onboarding.html',
    )


@login_required()
def dashboard(request):
    user_profile = request.user.profile

    # user_package = UserPackage.objects.filter(user=request.user).order_by('-purchased_at').first()

    # Check if it's the user's first visit to the dashboard
    if not request.session.get('message_displayed', False):
        # Set the session flag so the message isn't shown again
        request.session['message_displayed'] = True

        # Display the message
        messages.success(
            request,
            "Buy premium package today@ 2500Ksh and get 5000 cashback. Buy gold package @4500Ksh and get 9000 cashback instantly to your mpesa"
        )

    context = {
        "user_profile": user_profile,
        # "user_package": user_package
    }

    return render(
        request,
        'dashboard/index.html',
        context,
    )






















































# def get_referrals_by_package(user, package_name=None):
#     """Helper function to get referrals filtered by package type."""
#     referrals = Profile.objects.filter(invited_by=user).select_related('user')
#
#     referral_data = []
#     for referral in referrals:
#         user_package = UserPackage.objects.filter(user=referral.user).order_by('-purchased_at').first()
#
#         if package_name:
#             if not user_package or user_package.package.name.lower() != package_name.lower():
#                 continue  # Skip if the package does not match
#
#         referral_data.append({
#             "name": referral.user.get_full_name() or referral.user.username,
#             "phone": referral.phone_number,
#             "active_since": referral.user.date_joined.strftime('%Y-%m-%d'),
#             "package_plan": user_package.package.name if user_package else "No Package",
#             "account_status": referral.account_status,
#         })
#
#     return referral_data
#
#
# @login_required
# def all_referrals(request):
#     context = {
#         "user_profile": request.user.profile,
#         "referral_data": get_referrals_by_package(request.user),
#     }
#     return render(request, 'dashboard/pages/history/afilliates.html', context)
#
#
# @login_required
# def basic_referrals(request):
#     context = {
#         "user_profile": request.user.profile,
#         "referral_data": get_referrals_by_package(request.user, package_name="Basic"),
#     }
#     return render(request, 'dashboard/pages/history/basicafilliates.html', context)
#
#
# @login_required
# def premium_referrals(request):
#     context = {
#         "user_profile": request.user.profile,
#         "referral_data": get_referrals_by_package(request.user, package_name="Elite"),
#     }
#     return render(request, 'dashboard/pages/history/premiumafilliates.html', context)
#
#
# @login_required
# def gold_referrals(request):
#     context = {
#         "user_profile": request.user.profile,
#         "referral_data": get_referrals_by_package(request.user, package_name="Executive"),
#     }
#     return render(request, 'dashboard/pages/history/goldafilliates.html', context)
#
# @login_required()
# def dormant_referrals(request):
#     user_profile = request.user.profile
#
#     # Get dormant referrals invited by the user
#     referrals = Profile.objects.filter(
#         invited_by=request.user,
#         account_status=Profile.AccountStatus.DORMANT
#     ).select_related('user')
#
#     # Get user packages for referrals
#     referral_data = []
#     for referral in referrals:
#         user_package = UserPackage.objects.filter(user=referral.user).order_by('-purchased_at').first()
#
#         referral_data.append({
#             "name": referral.user.get_full_name() or referral.user.username,
#             "phone": referral.phone_number,
#             "active_since": referral.user.date_joined.strftime('%Y-%m-%d'),
#             "package_plan": user_package.package.name if user_package else "No Package",
#             "account_status": referral.account_status,
#         })
#
#     context = {
#         "user_profile": user_profile,
#         "referral_data": referral_data,
#     }
#
#     return render(request, 'dashboard/pages/history/dormantafilliates.html', context)