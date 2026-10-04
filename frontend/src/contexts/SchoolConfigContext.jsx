import { createContext, useContext, useState, useEffect, useCallback } from 'react'
import { configAPI, resolveAssetUrl } from '../services/api'
import { storage } from '../services/storage'

const SchoolConfigContext = createContext(null)

const DEFAULT_CONFIG = {
  school_name: 'School Management System',
  school_short_name: 'SMS',
  tagline: 'School Management System',
  logo_url: null,
  logo: null,
}

const LOCAL_HOST_RE = /^(localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\])$/i

/**
 * Normalise a media/logo URL so it is always safe to load on an HTTPS page.
 * - absolute http:// on a non-local host  -> upgraded to https://
 * - root-relative "/media/..."             -> resolved against the API base
 * Anything else (data:, blob:, https://) is returned untouched.
 */
function normalizeAssetUrl(value) {
  if (typeof value !== 'string' || !value) return value
  const url = value.trim()

  if (/^https?:\/\//i.test(url)) {
    try {
      const host = new URL(url).hostname
      if (url.toLowerCase().startsWith('http://') && !LOCAL_HOST_RE.test(host)) {
        return `https://${url.slice('http://'.length)}`
      }
    } catch {
      return url
    }
    return url
  }

  if (url.startsWith('/') && !url.startsWith('//')) {
    return resolveAssetUrl(url)
  }

  return url
}

function normalizeConfig(raw) {
  if (!raw || typeof raw !== 'object') return raw
  const next = { ...raw }
  for (const key of ['logo', 'logo_url', 'header_logo', 'header_logo_url']) {
    if (next[key]) next[key] = normalizeAssetUrl(next[key])
  }
  return next
}

function loadCachedConfig() {
  try {
    const cached = storage.getSync('schoolConfig')
    return cached ? normalizeConfig(JSON.parse(cached)) : DEFAULT_CONFIG
  } catch {
    return DEFAULT_CONFIG
  }
}

export function SchoolConfigProvider({ children }) {
  const [config, setConfig] = useState(loadCachedConfig)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [hasFetched, setHasFetched] = useState(false)

  const fetchConfig = useCallback(async () => {
    const token = await storage.get('authToken')
    if (!token) {
      setLoading(false)
      return
    }

    if (hasFetched) return

    try {
      setLoading(true)
      setError(null)
      const data = await configAPI.getConfig()
      const clean = normalizeConfig(data)
      setConfig(clean)
      setHasFetched(true)
      await storage.set('schoolConfig', JSON.stringify(clean))
    } catch (err) {
      setError(err)
      console.warn('School config fetch failed, using cached values')
    } finally {
      setLoading(false)
    }
  }, [hasFetched])

  const refetch = useCallback(() => {
    setHasFetched(false)
  }, [])

  useEffect(() => {
    ;(async () => {
      const token = await storage.get('authToken')
      if (token && !hasFetched) {
        fetchConfig()
      }
    })()
  }, [fetchConfig, hasFetched])

  const updateConfig = useCallback(async (newConfig) => {
    const clean = normalizeConfig(newConfig)
    setConfig(clean)
    await storage.set('schoolConfig', JSON.stringify(clean))
  }, [])

  const schoolName = config?.school_name || DEFAULT_CONFIG.school_name
  const schoolShortName = config?.school_short_name || DEFAULT_CONFIG.school_short_name
  const schoolLogo = config?.logo_url || config?.logo || null
  const schoolTagline = config?.tagline || DEFAULT_CONFIG.tagline

  return (
    <SchoolConfigContext.Provider value={{
      config,
      loading,
      error,
      updateConfig,
      refetch,
      schoolName,
      schoolShortName,
      schoolLogo,
      schoolTagline,
    }}>
      {children}
    </SchoolConfigContext.Provider>
  )
}

export function useSchoolConfig() {
  const context = useContext(SchoolConfigContext)
  if (!context) {
    throw new Error('useSchoolConfig must be used within a SchoolConfigProvider')
  }
  return context
}
