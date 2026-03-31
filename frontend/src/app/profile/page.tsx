"use client";

import { useEffect, useState } from "react";
import { useAuth } from "@/lib/auth-context";
import { api, UserStats } from "@/lib/api";
import { useRouter } from "next/navigation";
import { Loader2, Flame, Trophy, BookOpen, Clock, Zap } from "lucide-react";

export default function ProfilePage() {
  const { user, token, loading: authLoading } = useAuth();
  const router = useRouter();
  const [stats, setStats] = useState<UserStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!authLoading && !user) {
      router.push("/login");
      return;
    }
    if (token) {
      api.progress
        .getStats(token)
        .then(setStats)
        .catch(() => {})
        .finally(() => setLoading(false));
    }
  }, [user, token, authLoading, router]);

  if (authLoading || loading) {
    return (
      <div className="min-h-[50vh] flex items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-brand-500" />
      </div>
    );
  }

  if (!user) return null;

  const statCards = [
    {
      icon: Zap,
      label: "Total XP",
      value: stats?.xp_points ?? user.xp_points,
      color: "text-brand-500",
    },
    {
      icon: Flame,
      label: "Current Streak",
      value: `${stats?.current_streak ?? user.current_streak_days} days`,
      color: "text-orange-500",
    },
    {
      icon: Trophy,
      label: "Longest Streak",
      value: `${stats?.longest_streak ?? user.longest_streak_days} days`,
      color: "text-yellow-500",
    },
    {
      icon: BookOpen,
      label: "Lessons Completed",
      value: stats?.lessons_completed ?? 0,
      color: "text-green-500",
    },
    {
      icon: Clock,
      label: "Time Spent",
      value: stats?.total_time_seconds
        ? `${Math.round(stats.total_time_seconds / 60)} min`
        : "0 min",
      color: "text-purple-500",
    },
  ];

  return (
    <div className="container mx-auto px-4 py-12">
      {/* User Info */}
      <div className="flex items-center gap-4 mb-10">
        <div className="h-16 w-16 rounded-full bg-brand-100 dark:bg-brand-900 flex items-center justify-center text-2xl font-bold text-brand-500">
          {user.display_name.charAt(0).toUpperCase()}
        </div>
        <div>
          <h1 className="text-2xl font-bold">{user.display_name}</h1>
          <p className="text-sm text-muted-foreground">{user.email}</p>
          <span className="text-xs capitalize bg-secondary rounded-full px-2 py-0.5 mt-1 inline-block">
            {user.role}
          </span>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
        {statCards.map((stat) => (
          <div
            key={stat.label}
            className="rounded-xl border border-border p-4 text-center"
          >
            <stat.icon className={`h-6 w-6 mx-auto mb-2 ${stat.color}`} />
            <div className="text-2xl font-bold">{stat.value}</div>
            <div className="text-xs text-muted-foreground mt-1">{stat.label}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
