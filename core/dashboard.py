
import json
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db.models import Count, Q
from django.db.models.functions import TruncMonth
from django.utils import timezone


def dashboard_callback(request, context):
    User = get_user_model()

    now = timezone.localtime()
    current_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    # Get the starting month (six months including current month)
    start_month = (
        current_month - timedelta(days=180)
    ).replace(day=1)

    # Monthly user registrations
    monthly_data = (
        User.objects.filter(date_joined__gte=start_month)
        .annotate(month=TruncMonth("date_joined"))
        .values("month")
        .annotate(total=Count("id"))
        .order_by("month")
    )

    # Convert queryset into a dictionary
    monthly_dict = {
        item["month"].strftime("%Y-%m"): item["total"]
        for item in monthly_data
    }

    # Generate six months, including months with zero registrations
    months = []
    for i in range(6):
        month = (current_month - timedelta(days=30 * (5 - i))).replace(day=1)
        months.append(month)

    labels = [month.strftime("%b %Y") for month in months]
    values = [
        monthly_dict.get(month.strftime("%Y-%m"), 0)
        for month in months
    ]

    chart = {
        "labels": labels,
        "datasets": [{
            "label": "New users",
            "data": values,
            "backgroundColor": "var(--color-primary-600)",
            "borderRadius": 6,
        }],
    }

    # KPI statistics
    stats = User.objects.aggregate(
        total_users=Count("id"),
        active_users=Count("id", filter=Q(is_active=True)),
        staff_users=Count("id", filter=Q(is_staff=True)),
        monthly_users=Count(
            "id",
            filter=Q(
                date_joined__year=now.year,
                date_joined__month=now.month,
            ),
        ),
    )

    # Recent users
    recent = User.objects.order_by("-date_joined")[:5]

    context.update({
        "kpis": [
            {"title": "Total users", "value": stats["total_users"]},
            {"title": "Active users", "value": stats["active_users"]},
            {"title": "Staff users", "value": stats["staff_users"]},
            {"title": "Joined this month", "value": stats["monthly_users"]},
        ],
        "chart": json.dumps(chart),
        "recent_table": {
            "headers": ["Username", "Email", "Joined"],
            "rows": [
                [
                    user.username,
                    user.email,
                    timezone.localtime(user.date_joined).strftime("%Y-%m-%d"),
                ]
                for user in recent
            ],
        },
    })

    return context
