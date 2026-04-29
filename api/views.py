from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction
from django.db.models import Q, Count

from .models import Company, KBEntry, QueryLog
from .serializers import RegisterSerializer, LoginSerializer, KBEntrySerializer
from .permissions import IsAdminUser


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return str(refresh.access_token)


# 🔹 REGISTER
class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        data = request.data

        if User.objects.filter(username=data['username']).exists():
            return Response({"error": "Username exists"}, status=400)

        user = User.objects.create_user(
            username=data['username'],
            password=data['password'],
            email=data['email']
        )

        company = user.company
        company.company_name = data['company_name']
        company.save()

        token = get_tokens_for_user(user)

        return Response({
            "username": user.username,
            "company_name": company.company_name,
            "api_key": company.api_key,
            "access": token
        }, status=201)


# 🔹 LOGIN
class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        data = request.data

        user = authenticate(
            username=data['username'],
            password=data['password']
        )

        if not user:
            return Response({"error": "Invalid credentials"}, status=401)

        token = get_tokens_for_user(user)
        company = user.company

        return Response({
            "access": token,
            "company_name": company.company_name,
            "api_key": company.api_key
        })


# 🔹 QUERY
class QueryView(APIView):

    def post(self, request):
        search = request.data.get("search")

        if not search:
            return Response({"error": "Search required"}, status=400)

        company = request.user.company

        with transaction.atomic():
            results = KBEntry.objects.filter(
                Q(question__icontains=search) |
                Q(answer__icontains=search)
            )

            count = results.count()

            QueryLog.objects.create(
                company=company,
                search_term=search,
                results_count=count
            )

        serializer = KBEntrySerializer(results, many=True)

        return Response({
            "search": search,
            "count": count,
            "results": serializer.data
        })


# 🔹 ADMIN SUMMARY
class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):

        total_queries = QueryLog.objects.aggregate(
            total=Count('id')
        )['total']

        active_companies = QueryLog.objects.values(
            'company'
        ).distinct().count()

        top_terms = QueryLog.objects.values(
            'search_term'
        ).annotate(
            count=Count('id')
        ).order_by('-count')[:5]

        return Response({
            "total_queries": total_queries,
            "active_companies": active_companies,
            "top_search_terms": top_terms
        })