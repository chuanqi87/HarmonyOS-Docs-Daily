[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-13)

[]()[]()  
# 如何在Native侧区分ArkTS侧创建的ArrayBuffer和Uint8Array对象
 

问题详情
 
ArkTS层创建的ArrayBuffer和Uint8Array对象在Native层无法正确区分。
 
解决措施
 

- 使用[napi_is_arraybuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-napi-about-arraybuffer#napi_is_arraybuffer)接口判断数据是否为ArrayBuffer类型，若类型符合则结果为true。

- 使用[napi_is_typedarray](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-napi-about-array#napi_is_typedarray)接口判断Uint8Array类型数据，若类型符合则结果为true。
