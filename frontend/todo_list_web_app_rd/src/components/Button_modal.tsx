import { type ReactNode } from "react";
import Modal from "./Modal";
import Action_button from "./Action_button";
import { useModal } from "../hooks/useModal";

function Button_modal({ text, classes, children }: {text: string, classes: string, children: ReactNode}){
    const {isOpen, open, close} = useModal()

    return(
        <>
            <Action_button onClick={open} classes={classes}>{text}</Action_button>
            <Modal isOpen={isOpen} onClose={close}>
                {children}
            </Modal>
        </>
    )
}

export default Button_modal