import { useEffect, useState } from "react";
import { createPortal } from "react-dom"

function Return_button({ navigateTo }: {navigateTo: () => void}){
    const [container, setContainer] = useState<HTMLElement | null>(null);

    useEffect(() => {
        let portalContainer = document.getElementById("return-button-root");
        
        if (!portalContainer) {
            portalContainer = document.createElement('div');
            portalContainer.id = 'return-button-root';
            document.body.appendChild(portalContainer);
        }
        
        setContainer(portalContainer);
    }, []);

    if (!container) {
        return null; // or a loading state
    }

    return createPortal(
        <button 
            onClick={navigateTo} 
            className="inline-flex h-10 w-10 items-center justify-center rounded-full bg-stone-500 dark:bg-stone-700 text-white drop-shadow-sm transition-colors duration-150 hover:bg-stone-600 hover:dark:bg-stone-800"
        >
            <svg 
                xmlns="http://www.w3.org/2000/svg" 
                width="22" 
                height="22" 
                viewBox="0 0 24 24" 
                fill="none" 
                stroke="currentColor" 
                strokeWidth="2" 
                strokeLinecap="round" 
                strokeLinejoin="round"
            >
                <polyline points="15 18 9 12 15 6"></polyline>
            </svg>
        </button>,
        container
    );
}

export default Return_button