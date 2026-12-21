[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/basic-services-kit-faq-0008)

[]()[]()  
# Pocket2和PuraX机型进行UI适配，怎么区分
 

Q：Pocket2和PuraX机型进行UI适配，请问怎么区分这两个机型？
 
A：Pocket2和PuraX机型在展开态时都是横向断点sm，纵向断点lg，无法通过断点区分。可根据当前机型来判断，通过[设备信息](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-device-info)的marketName字段获取外部产品系列名称。
