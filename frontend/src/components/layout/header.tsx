"use client";

import Link from "next/link";
import { useAuth } from "@/lib/auth-context";
import { BookOpen, Search, Map, User, LogOut, Menu, X } from "lucide-react";
import { useState } from "react";

export function Header() {
  const { user, logout } = useAuth();
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 w-full border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="container mx-auto flex h-16 items-center justify-between px-4">
        {/* Logo */}
        <Link href="/" className="flex items-center gap-2 font-bold text-xl">
          <BookOpen className="h-6 w-6 text-brand-500" />
          <span className="text-foreground">Code</span>
          <span className="text-brand-500">Pathway</span>
        </Link>

        {/* Desktop Nav */}
        <nav className="hidden md:flex items-center gap-6">
          <Link
            href="/explore"
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            Explore
          </Link>
          <Link
            href="/paths"
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            <span className="flex items-center gap-1">
              <Map className="h-4 w-4" />
              Learning Paths
            </span>
          </Link>
          <Link
            href="/glossary"
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            Glossary
          </Link>
          <Link
            href="/search"
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            <Search className="h-4 w-4" />
          </Link>
        </nav>

        {/* Auth */}
        <div className="hidden md:flex items-center gap-4">
          {user ? (
            <div className="flex items-center gap-3">
              <span className="text-sm font-medium text-brand-500">
                {user.xp_points} XP
              </span>
              {user.current_streak_days > 0 && (
                <span className="text-sm text-orange-500">
                  🔥 {user.current_streak_days}
                </span>
              )}
              <Link
                href="/profile"
                className="flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground"
              >
                <User className="h-4 w-4" />
                {user.display_name}
              </Link>
              <button
                onClick={logout}
                className="text-sm text-muted-foreground hover:text-foreground"
              >
                <LogOut className="h-4 w-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-2">
              <Link
                href="/login"
                className="text-sm font-medium text-muted-foreground hover:text-foreground"
              >
                Sign In
              </Link>
              <Link
                href="/register"
                className="rounded-md bg-brand-500 px-4 py-2 text-sm font-medium text-white hover:bg-brand-600 transition-colors"
              >
                Get Started
              </Link>
            </div>
          )}
        </div>

        {/* Mobile menu toggle */}
        <button
          className="md:hidden text-foreground"
          onClick={() => setMobileOpen(!mobileOpen)}
        >
          {mobileOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
        </button>
      </div>

      {/* Mobile menu */}
      {mobileOpen && (
        <div className="md:hidden border-t border-border bg-background p-4 space-y-3">
          <Link href="/explore" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
            Explore
          </Link>
          <Link href="/paths" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
            Learning Paths
          </Link>
          <Link href="/glossary" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
            Glossary
          </Link>
          <Link href="/search" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
            Search
          </Link>
          <hr className="border-border" />
          {user ? (
            <>
              <Link href="/profile" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
                Profile ({user.xp_points} XP)
              </Link>
              <button onClick={() => { logout(); setMobileOpen(false); }} className="text-sm text-destructive">
                Sign Out
              </button>
            </>
          ) : (
            <>
              <Link href="/login" className="block text-sm font-medium" onClick={() => setMobileOpen(false)}>
                Sign In
              </Link>
              <Link href="/register" className="block text-sm font-medium text-brand-500" onClick={() => setMobileOpen(false)}>
                Get Started
              </Link>
            </>
          )}
        </div>
      )}
    </header>
  );
}
