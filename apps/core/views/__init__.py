from .home_views import HomeView
from .institutional_views import AboutView, PrivacyPolicyView, TermsOfUseView, TravelGuideView
from .post_views import PostDetailView
from .dashboard_views import (
	ComboCreateView,
	ComboDeleteView,
	ComboListView,
	ComboUpdateView,
	DashboardHelpView,
	DashboardHomeView,
	DashboardLoginView,
	DashboardLogoutView,
	PostCreateView,
	PostDeleteView,
	PostListView,
	PostUpdateView,
	PartnerCreateView,
	PartnerListView,
	PartnerUpdateView,
	ReviewListView,
	ReviewUpdateView,
	TourCreateView,
	TourListView,
	TourUpdateView,
	WhatsAppSettingsView,
)

__all__ = [
	"HomeView", "AboutView", "TravelGuideView", "PrivacyPolicyView", "TermsOfUseView", "PostDetailView",
	"DashboardHomeView", "DashboardHelpView", "DashboardLoginView", "DashboardLogoutView", "TourListView", "TourCreateView",
	"TourUpdateView", "ComboListView", "ComboCreateView", "ComboUpdateView", "ComboDeleteView",
	"PostListView", "PostCreateView", "PostUpdateView", "PostDeleteView",
	"PartnerListView", "PartnerCreateView", "PartnerUpdateView",
	"ReviewListView", "ReviewUpdateView",
	"WhatsAppSettingsView",
]
