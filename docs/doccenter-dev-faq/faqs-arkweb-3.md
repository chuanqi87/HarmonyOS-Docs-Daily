[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-3)

[]()[]()  
# 为什么Web组件的onKeyEvent键盘事件不生效
 

问题现象
 
Web组件设置onKeyEvent监听键盘事件，该事件不触发。
 
解决措施
 
onKeyEvent为通用键盘事件API，当前Web组件不支持该事件。Web组件监听键盘事件可以使用onInterceptKeyEvent回调函数。
 
参考链接
 
[onInterceptKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptkeyevent9)
