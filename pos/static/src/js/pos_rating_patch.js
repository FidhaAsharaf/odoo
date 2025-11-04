/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ProductCard } from "@point_of_sale/app/generic_components/product_card/product_card";



patch(ProductCard.prototype, {
    setup() {
        console.log('this product :',this)
        super.setup(...arguments);
        this.rating = Number(this.props.product.rating) || 0;
        this.stars = Array.from({ length: this.rating }, (_, i) => i);
    },
});

