import { createBrowserRouter, Navigate } from 'react-router-dom';
import { AppLayout } from '@/layouts/AppLayout';
import { LandingLayout } from '@/layouts/LandingLayout';
import { LandingPage } from '@/pages/Landing/LandingPage';
import { DashboardPage } from '@/pages/Dashboard/DashboardPage';
import { CarbonAnalyticsPage } from '@/pages/CarbonAnalytics/CarbonAnalyticsPage';
import { ForecastPage } from '@/pages/Forecast/ForecastPage';
import { GreenWindowsPage } from '@/pages/GreenWindows/GreenWindowsPage';
import { ActivitiesPage } from '@/pages/Activities/ActivitiesPage';
import { OptimizationPage } from '@/pages/Optimization/OptimizationPage';
<<<<<<< HEAD
//import { SchedulerPage } from '@/pages/Scheduler/SchedulerPage';
=======
>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824
import {SustainabilityPage}  from '@/pages/Sustainability/SustainabilityPage';
import { SettingsPage } from '@/pages/Settings/SettingsPage';
import { ProfilePage } from '@/pages/Profile/ProfilePage';
import { OrganizationPage } from '@/pages/Organization/OrganizationPage';
import { LoginPage } from '@/pages/Login/LoginPage';
import { ProtectedRoute } from '@/features/auth/ProtectedRoute';

export const router = createBrowserRouter([
  {
    element: <ProtectedRoute requireAuth={false} />,
    children: [
      {
        element: <LandingLayout />,
        children: [
          { path: '/', element: <LandingPage /> },
          { path: '/login', element: <LoginPage /> },
        ],
      },
    ],
  },
  {
    element: <ProtectedRoute requireAuth />,
    children: [
      {
        element: <AppLayout />,
        children: [
          { path: '/dashboard',     element: <DashboardPage /> },
          { path: '/carbon',        element: <CarbonAnalyticsPage /> },
          { path: '/forecast',      element: <ForecastPage /> },
          { path: '/windows',       element: <GreenWindowsPage /> },
          { path: '/activities',    element: <ActivitiesPage /> },
          { path: '/optimization',  element: <OptimizationPage /> },
          { path: '/impact',        element: <SustainabilityPage /> },
          { path: '/sustainability', element: <SustainabilityPage /> },
          { path: '/profile',       element: <ProfilePage /> },
          { path: '/organization',  element: <OrganizationPage /> },
          { path: '/settings',      element: <SettingsPage /> },
          // Redirect any unknown /app/** to dashboard
          { path: '*', element: <Navigate to="/dashboard" replace /> },
        ],
      },
    ],
  },
]);

