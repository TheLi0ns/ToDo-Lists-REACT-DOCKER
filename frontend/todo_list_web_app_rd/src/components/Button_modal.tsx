import { useState, type ReactNode } from "react";
import Modal from "./Modal";
import Action_button from "./Action_button";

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
            <Action_button onClick={handleOpenModal} classes={classes}>{text}</Action_button>
            <Modal isOpen={isModalOpen} onClose={handleCloseModal}>
                {children}
            </Modal>
        </>
    )
}

export default Button_modal