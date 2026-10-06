/**
 * Static-asset Worker for sms-3 (sms.darkzhub.asia).
 *
 * Why this exists: the SPA HTML was being cached by the browser while the
 * hashed files under /assets/ are pruned on every deploy. A user with the tab
 * open across a deploy then held an index.html pointing at chunks that no
 * longer existed, and the SPA fallback answered with text/html, producing
 * "Expected a JavaScript-or-Wasm module script but the server responded with a
 * MIME type of text/html".
 *
 * Fix: the HTML entry document is never cached, while content-hashed assets
 * stay immutable and long-lived.
 */
const IMMUTABLE = /\/assets\/.+-[A-Za-z0-9_-]{6,}\.(js|css|woff2?|ttf|png|jpe?g|svg|webp|ico)$/i

export default {
  async fetch(request, env) {
    const response = await env.ASSETS.fetch(request)
    const { pathname } = new URL(request.url)

    const isDocument =
      pathname === '/' ||
      pathname.endsWith('.html') ||
      response.headers.get('content-type')?.includes('text/html')

    if (isDocument) {
      const headers = new Headers(response.headers)
      headers.set('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
      headers.set('X-Content-Type-Options', 'nosniff')
      return new Response(response.body, {
        status: response.status,
        statusText: response.statusText,
        headers,
      })
    }

    if (IMMUTABLE.test(pathname)) {
      const headers = new Headers(response.headers)
      headers.set('Cache-Control', 'public, max-age=31536000, immutable')
      headers.set('X-Content-Type-Options', 'nosniff')
      return new Response(response.body, {
        status: response.status,
        statusText: response.statusText,
        headers,
      })
    }

    return response
  },
}