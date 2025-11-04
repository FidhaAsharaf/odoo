/** @odoo-module **/
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";

import { Orderline } from "@point_of_sale/app/generic_components/orderline/orderline";

import { patch } from "@web/core/utils/patch";
patch(PosOrderline.prototype, {
    setup(vals) {
        console.log('this :',this)
        return super.setup(...arguments);
    },
    getDisplayData() {
    const rating = Number(this.product_id.rating) || 0;
    return {
        ...super.getDisplayData(),
        brand: this.product_id.brand || "",
        rating: Number(this.product_id.rating) || 0,
        stars: Array.from({ length: rating }, (_, i) => i),
    };

    },});