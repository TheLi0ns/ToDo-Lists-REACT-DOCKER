type List = {
    id: number;
    name: string;
    color: string;
}

export interface ListProp{
    list: List
}

type Item = {
    id: number;
    text: string
    state: string
}

export interface ItemProp{
    item: Item
}