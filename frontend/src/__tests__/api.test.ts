/**
 * Tests for the API client module.
 * Tests the api object structure, URL building, and error handling.
 */

// Mock fetch globally
const mockFetch = jest.fn();
global.fetch = mockFetch;

// Must import after mocking fetch
import { api, ApiError } from "@/lib/api";

beforeEach(() => {
  mockFetch.mockReset();
});

describe("API client", () => {
  describe("structure", () => {
    it("has auth namespace", () => {
      expect(api.auth).toBeDefined();
      expect(api.auth.register).toBeInstanceOf(Function);
      expect(api.auth.login).toBeInstanceOf(Function);
      expect(api.auth.refresh).toBeInstanceOf(Function);
      expect(api.auth.me).toBeInstanceOf(Function);
      expect(api.auth.updateMe).toBeInstanceOf(Function);
    });

    it("has categories namespace", () => {
      expect(api.categories).toBeDefined();
      expect(api.categories.list).toBeInstanceOf(Function);
      expect(api.categories.get).toBeInstanceOf(Function);
      expect(api.categories.getLessons).toBeInstanceOf(Function);
    });

    it("has lessons namespace", () => {
      expect(api.lessons).toBeDefined();
      expect(api.lessons.list).toBeInstanceOf(Function);
      expect(api.lessons.get).toBeInstanceOf(Function);
    });

    it("has progress namespace", () => {
      expect(api.progress).toBeDefined();
      expect(api.progress.startLesson).toBeInstanceOf(Function);
      expect(api.progress.completeLesson).toBeInstanceOf(Function);
      expect(api.progress.getLessons).toBeInstanceOf(Function);
      expect(api.progress.getStats).toBeInstanceOf(Function);
    });

    it("has admin namespace", () => {
      expect(api.admin).toBeDefined();
      expect(api.admin.createCategory).toBeInstanceOf(Function);
      expect(api.admin.updateCategory).toBeInstanceOf(Function);
      expect(api.admin.createLesson).toBeInstanceOf(Function);
      expect(api.admin.updateLesson).toBeInstanceOf(Function);
      expect(api.admin.publishLesson).toBeInstanceOf(Function);
    });
  });

  describe("auth.login", () => {
    it("sends POST with credentials", async () => {
      const mockResponse = {
        access_token: "mock-access",
        refresh_token: "mock-refresh",
        token_type: "bearer",
      };
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => mockResponse,
      });

      const result = await api.auth.login({
        email: "test@example.com",
        password: "password123",
      });

      expect(mockFetch).toHaveBeenCalledTimes(1);
      const [url, options] = mockFetch.mock.calls[0];
      expect(url).toContain("/auth/login");
      expect(options.method).toBe("POST");
      expect(JSON.parse(options.body)).toEqual({
        email: "test@example.com",
        password: "password123",
      });
      expect(result).toEqual(mockResponse);
    });
  });

  describe("categories.list", () => {
    it("sends GET request to /categories", async () => {
      const mockCategories = [
        { id: "1", slug: "apis", name: "APIs", lesson_count: 5 },
      ];
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => mockCategories,
      });

      const result = await api.categories.list();

      expect(mockFetch).toHaveBeenCalledTimes(1);
      const [url] = mockFetch.mock.calls[0];
      expect(url).toContain("/categories");
      expect(result).toEqual(mockCategories);
    });
  });

  describe("lessons.list", () => {
    it("builds query params correctly", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => [],
      });

      await api.lessons.list({ category: "apis", difficulty: "beginner", tag: "http" });

      const [url] = mockFetch.mock.calls[0];
      expect(url).toContain("category=apis");
      expect(url).toContain("difficulty=beginner");
      expect(url).toContain("tag=http");
    });

    it("works without params", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => [],
      });

      await api.lessons.list();

      const [url] = mockFetch.mock.calls[0];
      expect(url).toContain("/lessons");
      expect(url).not.toContain("?");
    });
  });

  describe("progress", () => {
    it("sends auth token for startLesson", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => ({ status: "started", progress_pct: 0 }),
      });

      await api.progress.startLesson("lesson-123", "my-token");

      const [, options] = mockFetch.mock.calls[0];
      expect(options.headers.Authorization).toBe("Bearer my-token");
      expect(options.method).toBe("POST");
    });

    it("sends auth token for completeLesson", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 200,
        json: async () => ({ status: "completed", xp_earned: 10, total_xp: 10 }),
      });

      await api.progress.completeLesson("lesson-123", "my-token");

      const [url, options] = mockFetch.mock.calls[0];
      expect(url).toContain("/progress/lesson/lesson-123/complete");
      expect(options.headers.Authorization).toBe("Bearer my-token");
    });
  });

  describe("error handling", () => {
    it("throws on non-ok response", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: false,
        status: 404,
        json: async () => ({ detail: "Not found" }),
      });

      await expect(api.categories.get("nonexistent")).rejects.toThrow();
    });

    it("handles 204 No Content", async () => {
      mockFetch.mockResolvedValueOnce({
        ok: true,
        status: 204,
        json: async () => null,
      });

      const result = await api.categories.list();
      expect(result).toBeNull();
    });
  });
});
