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

from django.core.mail import EmailMultiAlternatives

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


        subject = "Your CROWN Login Code"

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Your Login Code</title>
        </head>

        <body style="
            margin: 0;
            padding: 30px 15px;
            background-color: #f5f5f5;
            font-family: Arial, sans-serif;
        ">

            <div style="
                max-width: 480px;
                margin: auto;
                background: #ffffff;
                border-radius: 12px;
                padding: 35px 25px;
                text-align: center;
            ">

                <h1 style="
                    color: #f32183;
                    font-size: 28px;
                    margin-bottom: 25px;
                ">CROWN</h1>

                <h2 style="color: #222222;">
                    Verify Your Email
                </h2>

                <p style="
                    color: #666666;
                    font-size: 15px;
                    line-height: 1.6;
                ">
                    Use the verification code below to complete your login.
                </p>

                <div style="
                    background: #fff0f6;
                    color: #f32183;
                    font-size: 32px;
                    font-weight: bold;
                    letter-spacing: 8px;
                    padding: 20px;
                    margin: 25px 0;
                    border-radius: 8px;
                ">
                    {otp}
                </div>

                <p style="color: #777777; font-size: 14px;">
                    This code is valid for a limited time.
                    Do not share it with anyone.
                </p>

                <hr style="
                    border: none;
                    border-top: 1px solid #eeeeee;
                    margin: 30px 0 20px;
                ">

                <p style="color: #999999; font-size: 12px;">
                    If you did not request this code, you can safely ignore this email.
                </p>

                <p style="color: #999999; font-size: 12px;">
                    &copy; 2026 CROWN. All rights reserved.
                </p>

            </div>

        </body>
        </html>
        """

        email = EmailMultiAlternatives(
            subject=subject,
            body=f"Your CROWN verification code is {otp}. Do not share it with anyone.",
            from_email="noreply@streamapp.com",
            to=[email],
        )

        email.attach_alternative(html_content, "text/html")
        email.send()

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