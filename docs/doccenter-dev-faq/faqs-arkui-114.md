[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-114)

[]()[]()  
# ArkUI中icon资源锯齿感严重
 

解决方案
 
Image组件的插值效果interpolation默认为ImageInterpolation.None，可能会导致锯齿问题，因此可以通过设置interpolation为High/Medium/Low来减少锯齿效果。
 
参考链接
 
[ImageInterpolation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#imageinterpolation)
