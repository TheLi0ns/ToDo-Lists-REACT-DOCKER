import { useState, type ReactNode } from "react";
import Modal from "./Modal";

function Button_modal({ text, classes, children }: {string, string, ReactNode}){
    const [isModalOpen, setIsModalOpen] = useState(false);

    const handleOpenModal = () => {
        setIsModalOpen(true);
    };

    const handleCloseModal = () => {
        setIsModalOpen(false);
    };

    return(
        <>
            <button onClick={handleOpenModal} className={`${classes} card shadow-lg dark:bg-teal-800 bg-teal-300 rounded-sm px-3 dark:text-white hover:dark:bg-teal-900`}>{text}</button>
            <Modal isOpen={isModalOpen} onClose={handleCloseModal}>
                {children}
            </Modal>
        </>
    )
}

export default Button_modal