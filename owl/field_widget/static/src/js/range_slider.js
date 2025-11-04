///**@odoo-module */
//import { registry } from "@web/core/registry"
//import { standardFieldProps } from "@web/views/fields/standard_field_props";
//import { Component , useState } from "@odoo/owl";
//
//export class RangeSliderField extends Component {
//  static template = 'FieldRangeSlider';
//  setup(){
//       const {min,max} = this.__owl__.parent.props.fieldInfo.attrs
//       this.state = useState({
//           value : this.props.record.data[this.props.name],
//           min : min,
//           max : max,
//       });
//  }
//  getValue(e) {
//       const config = this.env.model.config
//       this.state.value = e.srcElement.value
//       this.env.model.orm.write(config.resModel,
//                               [config.resId], {
//                               [this.props.name]: this.state.value,
//       });
//  }
//}
//export const rangeSliderField = {
//   component: RangeSliderField,
//   displayName: "RangeSliderField",
//   supportedTypes: ["int"],
//};
//registry.category("fields").add("RangeSliderField", rangeSliderField);
/** @odoo-module */

import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";
import { Component, useState } from "@odoo/owl";

export class RangeSliderField extends Component {
    static template = "FieldRangeSlider";
    static props = {
        ...standardFieldProps,
    };

    setup() {
        console.log('setup triggered')
        const options = this.props.options || {};
        console.log('prop data :',this.props.record.data,this.props.name)
        const initialValue = this.props.record.data[this.props.name] ?? 0;
        this.state = useState({
            value: initialValue,
            min: options.min || 1,
            max: options.max || 10,
        });
    }

    getValue(e) {
        console.log('get value triggered')
        const config = this.env.model.config;
        this.state.value = e.srcElement.value;
        if (config.resId){
        this.env.model.orm.write(
            config.resModel,
            [config.resId],
            {
                [this.props.name]: this.state.value,
            }
        );
        }
        else{
            this.props.record.update({ [this.props.name]: this.state.value });
        }
    }
}

export const rangeSliderField = {
    component: RangeSliderField,
    displayName: "Range Slider Field",
    supportedTypes: ["integer"],
};

registry.category("fields").add("RangeSliderField", rangeSliderField);