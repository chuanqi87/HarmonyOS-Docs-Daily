[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-59)

[]()[]()  
# 弹窗组件无法进入onPageShow方法
 

自定义弹窗作为自定义组件的一种，拥有自定义组件生命周期aboutToAppear和aboutToDisappear。
 
onPageShow和onPageHide仅作为页面生命周期提供，@Entry修饰的自定义组件定义为页面，不适用于自定义弹窗。
 
参考链接
 
[自定义组件生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-page-custom-components-lifecycle)
