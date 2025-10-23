import type { JSX } from "react";
import type { GroupBase, OptionProps, ValueContainerProps, SingleValue } from "react-select";
import Select from "react-select";

interface OptionType {
  label: string;
  value: string;
}

function MySelect(
  { id, options, option_comp, valueContainer_comp, defaultValue = options[0], onChange }:
  {
    id: string;
    options: OptionType[]; 
    option_comp?: (props: OptionProps<OptionType, false, GroupBase<OptionType>>) => JSX.Element; 
    valueContainer_comp?: (props: ValueContainerProps<OptionType, false, GroupBase<OptionType>>) => JSX.Element; 
    defaultValue?: OptionType;
    onChange: (value: SingleValue<OptionType>) => void;
  }
) {
  return (
    <Select 
      id={id}
      options={options}
      classNames={{
        container: () => 'relative bg-gray-300 dark:bg-gray-700',
        control: () => `border-gray-300 dark:bg-gray-700 
            focus:border-blue-500 focus:dark:border-blue-900
            rounded-lg bg-gray-100 dark:bg-gray-700 transition-colors`,
        input: () => 'text-gray-900',
        menu: () => 'mt-1 border border-gray-900 rounded-lg shadow-lg bg-white z-10',
        menuList: () => 'py-1 dark:bg-gray-700 bg-gray-200',
        indicatorsContainer: () => 'absolute right-0 h-full bg-gray-100 dark:bg-gray-700',
        dropdownIndicator: () => 'hover:bg-gray-100 dark:hover:bg-gray-600 p-1 text-gray-600 dark:text-gray-300',
        valueContainer: (base) => `${base} bg-gray-100 dark:bg-gray-700 dark:text-white`,
        singleValue: (base) => `${base} bg-gray-100 dark:bg-gray-700 dark:text-white`,
        option: (base) => `${base}  bg-gray-100 hover:bg-gray-300 dark:bg-gray-700 dark:hover:bg-gray-600 dark:text-white`
      }}
      components={{
        ...(option_comp && { Option: option_comp }),
        ...(valueContainer_comp && { ValueContainer: valueContainer_comp })
      }}
      isClearable={false}
      isSearchable={false}
      defaultValue={defaultValue}
      onChange={onChange}
    />
  );
}

export default MySelect;