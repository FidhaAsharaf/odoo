/** @odoo-module **/
import { registry } from "@web/core/registry";
import { Component, useState } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc";

class SystrayIcon extends Component {
    setup() {
        this.state = useState({
            showPopup: false,
            weather: null,
        });
        this.apiKey = "1cb7464da19f06485a0bbeb1241c772f";
    }

    async togglePopup() {
        this.state.showPopup = !this.state.showPopup;
        if (this.state.showPopup) {
            const location = await rpc("/weather/company_location", {});
            this.lat = location.lat;
            this.lon = location.lon;
            await this.fetchWeather();
        }
    }



    async fetchWeather() {
        try {
            const response = await fetch(
                `https://api.openweathermap.org/data/2.5/weather?lat=${this.lat}&lon=${this.lon}&appid=${this.apiKey}&units=metric`
            );
            const data = await response.json();

            this.state.weather = {
                location: data.name,
                weatherMain: data.weather[0].main,
                tempCurrent: data.main.temp,
                humidity: data.main.humidity,
                windSpeed: data.wind.speed,
                lastUpdate: new Date(data.dt * 1000).toLocaleString(),
            };
        } catch (error) {
            console.error(error);
            this.state.weather = { error: "Failed to fetch weather data" };
        }
    }
}


SystrayIcon.template = "systray_icon";

export const systrayItem = {
    Component: SystrayIcon,
};

registry.category("systray").add("SystrayIcon", systrayItem, { sequence: 1 });
