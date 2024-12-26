import { useState, useCallback } from "react"
import { Button } from "@/components/ui/button"
import { X } from "lucide-react"
import { Switch } from "@/components/ui/switch"
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from "@/components/ui/accordion"
import { CookiePreferences, savePreferences, loadPreferences } from "@/lib/cookiePreferences"

declare global {
  interface Window {
    gtag: (
      command: 'config' | 'event' | 'consent',
      eventName: string,
      params?: {
        [key: string]: string | number | boolean | undefined;
      }
    ) => void;
  }
}

function ManagePreferencesModal({ onClose }: { onClose: () => void }) {
  const [preferences, setPreferences] = useState<CookiePreferences>(() => 
    loadPreferences() || {
      functional: false,
      performance: false,
      targeting: false,
      analytics: false,
    }
  );

  const updateGTMConsent = (preferences: CookiePreferences) => {
    window.gtag('consent', 'update', {
      ad_storage: preferences.targeting ? 'granted' : 'denied',
      analytics_storage: preferences.analytics ? 'granted' : 'denied',
      functionality_storage: preferences.functional ? 'granted' : 'denied',
      personalization_storage: preferences.performance ? 'granted' : 'denied',
    });
  };

  const handleToggle = useCallback((key: keyof CookiePreferences) => {
    const newPreferences = {
      ...preferences,
      [key]: !preferences[key],
    };
    setPreferences(newPreferences);
    savePreferences(newPreferences);
    updateGTMConsent(newPreferences);
  }, [preferences]);

  const handleAcceptAll = useCallback(() => {
    const allAccepted = {
      functional: true,
      performance: true,
      targeting: true,
      analytics: true,
    };
    setPreferences(allAccepted);
    savePreferences(allAccepted);
    updateGTMConsent(allAccepted);
    onClose();
  }, [onClose]);

  const handleRejectAll = useCallback(() => {
    const allRejected = {
      functional: false,
      performance: false,
      targeting: false,
      analytics: false,
    };
    setPreferences(allRejected);
    savePreferences(allRejected);
    updateGTMConsent(allRejected);
    onClose();
  }, [onClose]);

  const handleSaveSelection = useCallback(() => {
    savePreferences(preferences);
    onClose();
  }, [preferences, onClose]);

  return (
    <>
      <div className="flex justify-between items-start">
        <h2 className="text-xl font-semibold">Manage Cookie Preferences</h2>
        <Button 
          variant="ghost" 
          className="h-8 w-8 rounded-sm opacity-70 hover:opacity-100 -mr-2 -mt-2" 
          onClick={onClose}
        >
          <X className="h-4 w-4" />
        </Button>
      </div>

      <Accordion type="multiple" className="w-full my-4">
        <AccordionItem value="necessary">
          <AccordionTrigger>Necessary Cookies</AccordionTrigger>
          <AccordionContent>
            <div className="flex items-center justify-between">
              <div className="text-sm text-muted-foreground">
                These cookies are essential for the website to function properly.
              </div>
              <div className="text-sm font-medium">Always Active</div>
            </div>
          </AccordionContent>
        </AccordionItem>

        {[
          {
            id: "functional" as keyof CookiePreferences,
            title: "Functional Cookies",
            description: "Enable personalized features and save your preferences.",
          },
          {
            id: "performance" as keyof CookiePreferences,
            title: "Performance Cookies",
            description: "Help us understand how visitors interact with our website.",
          },
          {
            id: "targeting" as keyof CookiePreferences,
            title: "Targeting and Advertising Cookies",
            description: "Allow us to deliver personalized advertisements.",
          },
          {
            id: "analytics" as keyof CookiePreferences,
            title: "Statistics/Analytics Cookies",
            description: "Help us understand and analyze how you use our website.",
          },
        ].map((cookie) => (
          <AccordionItem key={cookie.id} value={cookie.id}>
            <AccordionTrigger>{cookie.title}</AccordionTrigger>
            <AccordionContent>
              <div className="flex items-center justify-between">
                <div className="text-sm text-muted-foreground">
                  {cookie.description}
                </div>
                <Switch 
                  checked={preferences[cookie.id]}
                  onCheckedChange={() => handleToggle(cookie.id)}
                />
              </div>
            </AccordionContent>
          </AccordionItem>
        ))}
      </Accordion>

      <div className="flex flex-col sm:flex-row gap-3 justify-end">
        <Button 
          variant="outline" 
          className="sm:order-first"
          onClick={handleRejectAll}
        >
          Reject All
        </Button>
        <Button 
          variant="secondary"
          onClick={handleSaveSelection}
        >
          Allow Selection
        </Button>
        <Button 
          onClick={handleAcceptAll}
        >
          Accept All Cookies
        </Button>
      </div>
    </>
  )
}

// Update your main component to handle the preferences state
export default function CookieSelectionModal() {
  const [showPreferences, setShowPreferences] = useState(false);
  const [hasSetPreferences, setHasSetPreferences] = useState(() => !!loadPreferences());

  const handleClose = useCallback(() => {
    setShowPreferences(false);
    setHasSetPreferences(true);
  }, []);

  // Check if gtag is available
  if (typeof window.gtag !== 'function') {
    console.warn("GTM is not initialized. Consent management will not function properly.");
    return null; // or render a warning message
  }

  if (hasSetPreferences) {
    return null;
  }

  return (
    <div className="fixed bottom-4 left-4 z-50 w-full max-w-[550px] rounded-lg border bg-white p-6 shadow-lg">
      {showPreferences ? (
        <ManagePreferencesModal 
          onClose={handleClose}
        />
      ) : (
        <BaseModal 
          onManage={() => setShowPreferences(true)}
          setHasSetPreferences={setHasSetPreferences}
          onClose={handleClose}
        />
      )}
    </div>
  );
}

function BaseModal({ 
  onManage, 
  setHasSetPreferences,
  onClose 
}: { 
  onManage: () => void;
  setHasSetPreferences: (value: boolean) => void;
  onClose: () => void;
}) {
  const updateGTMConsent = (preferences: CookiePreferences) => {
    window.gtag('consent', 'update', {
      ad_storage: preferences.targeting ? 'granted' : 'denied',
      analytics_storage: preferences.analytics ? 'granted' : 'denied',
      functionality_storage: preferences.functional ? 'granted' : 'denied',
      personalization_storage: preferences.performance ? 'granted' : 'denied',
    });
  };

  const handleRejectAll = useCallback(() => {
    const allRejected = {
      functional: false,
      performance: false,
      targeting: false,
      analytics: false,
    };
    savePreferences(allRejected);
    updateGTMConsent(allRejected);
    setHasSetPreferences(true);
    onClose();
  }, [setHasSetPreferences, onClose]);

  const handleAcceptAll = useCallback(() => {
    const allAccepted = {
      functional: true,
      performance: true,
      targeting: true,
      analytics: true,
    };
    savePreferences(allAccepted);
    updateGTMConsent(allAccepted);
    setHasSetPreferences(true);
    onClose();
  }, [setHasSetPreferences, onClose]);

  return (
    <>
      <div className="flex justify-between items-start">
        <h2 className="text-xl font-semibold">We Value Your Privacy</h2>
      </div>

      <div className="py-4">
        <p className="text-sm text-muted-foreground">
          We use cookies to enhance your experience on our website. Cookies help us understand
          how you use our site, improve your browsing experience, and serve you personalized
          content and advertisements.
        </p>
      </div>

      <div className="flex flex-col sm:flex-row gap-3 justify-end">
        <Button 
          variant="outline" 
          className="sm:order-first"
          onClick={onManage}
        >
          Manage Preferences
        </Button>
        <Button 
          variant="secondary"
          onClick={handleRejectAll}
        >
          No, Reject All
        </Button>
        <Button 
          onClick={handleAcceptAll}
        >
          Yes, Accept All
        </Button>
      </div>
    </>
  );
}
