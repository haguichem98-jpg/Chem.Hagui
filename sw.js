// Retired service worker.
// An old game used to live at the site root and saved itself on phones here.
// This file replaces that worker, clears the saved copies and unregisters
// itself, so returning visitors always get the current site.
self.addEventListener("install", () => self.skipWaiting());

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(keys.filter((k) => /^star-catcher-v\d+$/.test(k)).map((k) => caches.delete(k)));
      await self.registration.unregister();
      const clients = await self.clients.matchAll({ type: "window" });
      clients.forEach((client) => client.navigate(client.url));
    })()
  );
});
