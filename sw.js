// Retired root service worker.
// The Star Catcher game used to live at the site root and cached itself here.
// It now lives in /star-catcher/. This file replaces the old worker, clears its
// cache and unregisters itself so visitors always get the current portfolio.
self.addEventListener("install", () => self.skipWaiting());

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(keys.filter((k) => k === "star-catcher-v1").map((k) => caches.delete(k)));
      await self.registration.unregister();
      const clients = await self.clients.matchAll({ type: "window" });
      clients.forEach((client) => client.navigate(client.url));
    })()
  );
});
