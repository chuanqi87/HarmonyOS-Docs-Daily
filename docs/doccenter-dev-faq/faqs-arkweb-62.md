[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-62)

[]()[]()  
# 使用Web组件，在哪个回调事件中可以设置自定义用户代理
 

建议在[onControllerAttached](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#oncontrollerattached10)回调事件中，使用[setCustomUserAgent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setcustomuseragent10)来设置自定义用户代理。
