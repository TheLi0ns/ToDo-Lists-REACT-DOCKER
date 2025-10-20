function Action_button(
    {onClick = ()=>{}, classes = "", children = ""}: 
    {onClick?: ()=>void; classes?: string, children?: string}
){
    
    return(
        <button onClick={onClick} className={`${classes} card shadow-lg dark:bg-teal-800 bg-teal-300 rounded-sm px-3 dark:text-white hover:dark:bg-teal-900`}>{children}</button>
    );
}

export default Action_button