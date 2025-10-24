export function getPin(pinShape: string, pinColor: string){
    return pinShape == "square" && pinColor == "orange" ? "🟧" :
        pinShape == "square" && pinColor == "yellow" ? "🟨" :
        pinShape == "square" && pinColor == "green" ? "🟩" :
        pinShape == "circle" && pinColor == "orange" ? "🟠" :
        pinShape == "circle" && pinColor == "yellow" ? "🟡" :
       "🟢"
}

export type List = {
    id: number;
    name: string;
    color: string;
    pinShape: "square" | "circle";
    pinColor: "orange" | "yellow" | "green";
}

export type ListCreate = {
    name: string;
    color: string;
    pinShape: string;
    pinColor: string;
}

export interface ListProp{
    list: List
}

export const itemStates = ["", "ToDo", "In corso", "Completato"] as const

export type Item = {
    id: number;
    text: string
    state: typeof itemStates[number]
    list_id: number
}

export type ItemCreate = {
    text: string
    state: typeof itemStates[number]
}

export interface ItemProp{
    item: Item
}