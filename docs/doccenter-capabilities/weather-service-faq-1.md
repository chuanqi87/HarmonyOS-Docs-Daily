[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/weather-service-faq-1)

[]()[]()   
# 如何获取指定城市的天气数据
   
    
先调用[getAddressesFromLocationName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocationname-1)方法获取指定城市的经纬度信息，然后根据返回的经纬度数据调用[getWeather](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/weather-service-weatherservice#weatherservicegetweather)方法获取天气数据。
