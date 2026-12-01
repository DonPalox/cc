const CACHE_NAME = 'quanta-atlas-v1';
const PRECACHE_URLS = ['/', '/manifest.webmanifest', '/icons/icon-192.png'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE_URLS))
      .then(() => self.skipWaiting()),
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))),
      )
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  // Network-first with cache fallback for public read-only curriculum & search routes
  if (url.pathname.startsWith('/api/curriculum/')) {
    event.respondWith(
      fetch(request)
        .then((res) => {
          if (res.ok) {
            const copy = res.clone();
            void caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
          }
          return res;
        })
        .catch(async () => {
          const cached = await caches.match(request);
          return cached || new Response('{"error":"offline"}', { status: 503, headers: { 'Content-Type': 'application/json' } });
        }),
    );
    return;
  }

  // Never cache mutable auth, progress, grader, quantum, or instructor API endpoints
  if (url.pathname.startsWith('/api/')) {
    return;
  }

  // Static assets & SPA navigation: cache-first with background revalidation + offline SPA shell
  event.respondWith(
    caches.match(request).then((cached) => {
      const networkFetch = fetch(request)
        .then((res) => {
          if (res.ok) {
            const copy = res.clone();
            void caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
          }
          return res;
        })
        .catch(() => null);

      if (cached) return cached;
      return networkFetch.then((res) => {
        if (res) return res;
        if (request.mode === 'navigate') {
          return caches.match('/').then((shell) => shell || Response.error());
        }
        return Response.error();
      });
    }),
  );
});
