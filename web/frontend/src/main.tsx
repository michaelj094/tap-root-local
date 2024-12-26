import './htmx.ts'
import './index.css'
import 'vite/modulepreload-polyfill';
import 'flowbite';
import { createRoot } from 'react-dom/client';
import Calendar from './calendar.tsx';
import EINInfoModal from '@/components/EINInfoModal.tsx';
import SearchButton from '@/components/search-button.tsx';
import CookieSelectionModal from '@/components/CookieSelectionModal.tsx';
import ProfileUploader from './components/profile-uploader.tsx';

// Search button
const searchButton = document.getElementById('search-button')
if (searchButton) {
    const searchButtonRoot = createRoot(searchButton)
    searchButtonRoot.render(<SearchButton />)
}

// Load calendar app
const calendarDomNode = document.getElementById('calendar-container')
if (calendarDomNode) {
    const root = createRoot(calendarDomNode)
    const type = calendarDomNode.getAttribute('data-type')
    const id = calendarDomNode.getAttribute('data-id')
    root.render(<Calendar type={type!} id={id!} />)
}

// EIN info modal
const einModal = document.getElementById('ein-info-modal')
if (einModal) {
    const einModalRoot = createRoot(einModal)
    einModalRoot.render(<EINInfoModal />)
}

const uploaderDomNode = document.getElementById('uploader')
if (uploaderDomNode) {
    const root = createRoot(uploaderDomNode)
    root.render(<ProfileUploader />)
}

// Cookie selection modal
const cookieSelectionModal = document.getElementById('cookie-selection-modal')
if (cookieSelectionModal) {
    const cookieSelectionModalRoot = createRoot(cookieSelectionModal)
    cookieSelectionModalRoot.render(<CookieSelectionModal />)
}
