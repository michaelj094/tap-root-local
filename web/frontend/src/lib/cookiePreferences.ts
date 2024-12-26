import Cookies from 'js-cookie';

export interface CookiePreferences {
  functional: boolean;
  performance: boolean;
  targeting: boolean;
  analytics: boolean;
}

const COOKIE_PREFERENCES_KEY = 'cookiePreferences';

export const savePreferences = (preferences: CookiePreferences) => {
  Cookies.set(COOKIE_PREFERENCES_KEY, JSON.stringify(preferences), {
    expires: 365,
    sameSite: 'strict'
  });
};

export const loadPreferences = (): CookiePreferences | null => {
  const saved = Cookies.get(COOKIE_PREFERENCES_KEY);
  return saved ? JSON.parse(saved) : null;
};
