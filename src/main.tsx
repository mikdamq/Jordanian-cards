import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/cairo/400.css';
import '@fontsource/cairo/600.css';
import '@fontsource/cairo/800.css';
import '@fontsource/almarai/700.css';
import '@fontsource/almarai/800.css';
import './styles.css';
import App from './App';
import { ErrorBoundary } from './ErrorBoundary';
import { startAnalytics } from './lib/analytics';
import { initInstall } from './lib/install';
import { trackVenue } from './lib/venue';

startAnalytics();
initInstall();
trackVenue();

// The page loaded fine, so a later failed load may reload once again (see index.html).
try {
  sessionStorage.removeItem('wk.reloaded');
} catch {
  // Storage unavailable: the reload guard simply stays off.
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </StrictMode>,
);
