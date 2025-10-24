import { createContext, useEffect, type ReactNode } from 'react';
import { createPortal } from 'react-dom';

export const ModalContext = createContext(()=>{})

function Modal({ isOpen, onClose, children }: 
    {isOpen: boolean; onClose: () => void; children: ReactNode;}) {
  useEffect(() => {
    const handleEscape = (e: { key: string; }) => {
      if (e.key === 'Escape') {
        onClose();
      }
    };

    if (isOpen) {
      document.addEventListener('keydown', handleEscape);
      document.body.style.overflow = 'hidden';
    }

    return () => {
      document.removeEventListener('keydown', handleEscape);
      document.body.style.overflow = 'unset';
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return createPortal(
    <div onClick={onClose} className='fixed inset-0 bg-gray-900/90'>
      <div  onClick={(e) => e.stopPropagation()}  className="
        fixed inset-y-30
        inset-x-20
        sm:inset-x-40
        md:inset-x-60
        lg:inset-x-80
        xl:inset-x-90
        2xl:inset-x-100
        flex flex-col z-50 p-4 dark:bg-gray-900 bg-white card shadow-lg border-4 border-gray-400"
      >
        <div className="flex-shrink-0 mb-4 flex justify-end">
          <button onClick={onClose} className="inline-flex h-10 w-10 items-center justify-center rounded-full bg-stone-500 dark:bg-stone-700 text-white drop-shadow-sm transition-colors duration-150 hover:bg-stone-600 hover:dark:bg-stone-800">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
              <path d="M18 6L6 18M6 6l12 12" />
            </svg>
          </button>
        </div>
        <div className="flex flex-col flex-grow min-h-0 items-center">
          <div className="relative bg-gray-200 dark:bg-gray-800 rounded-lg shadow-xl w-fit h-fit p-3">
            <ModalContext value={onClose}>
              {children}
            </ModalContext>
          </div>
        </div>
      </div>
    </div>,
    document.getElementById("modal-root")!
  );
};

export default Modal;