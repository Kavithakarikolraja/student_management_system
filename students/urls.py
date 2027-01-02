from django.urls import path
from . import views

app_name = "students"


		# • "" → views.student_list (name="list")
		# • "create/" → views.student_create (name="create")
		# • "<int:student_id>/" → views.student_detail (name="detail")
		# • "department/<str:dept_name>/" → views.student_by_department (name="by_department")
		# • "profile/<slug:profile_slug>/" → views.student_profile_slug (name="profile_slug")


urlpatterns =[
    path("",views.student_list,name="list"),
    path("create/",views.create_student,name="create"),
    path("<int:student_id>/",views.student_detail,name="detail"),
    path("department/<str:dept_name>/",views.student_by_department,name="by_department"),
    path("profile/<slug:profile_slug>/",views.student_profile_slug,name="profile_slug"),
    path("pages/", views.student_page_list, name="page_list"),
    path("pages/<int:student_id>/", views.student_page_detail, name="page_detail"),
    path("pages/register/",views.student_register,name="student_register"),
    path("pages/<int:student_id>/edit/",views.student_edit,name="page_edit"),
    path("pages/<int:student_id>/delete/",views.student_delete,name="page_delete"),
    path("reports/",views.student_reports,name="student_reports"),
    path("login/",views.login_view,name="login"),
    path("register/",views.register_view,name="register"),
    path("logout/",views.logout_view,name="logout"),
    path("admin-dashboard/",views.admin_dashboard_view,name="admin_dashboard"),
    path("student-dashboard/",views.student_dashboard_view,name="student_dashboard"),
    path("fbv/",views.visit_counter_fbv,name="fbv_counter"),
    path("set-theme/",views.set_theme,name="set_theme"),
    path("read-theme/",views.read_theme,name="read_theme"),
    path("cbv/",views.visitCounterCBV.as_view(),name="cbv_counter"),
    path("cbv-students/", views.StudentListView.as_view(), name="student_list"),
    path("cbv-students/<int:pk>/", views.StudentDetailView.as_view(), name="student_detail"),
]