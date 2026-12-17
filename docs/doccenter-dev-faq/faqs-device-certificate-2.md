[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-device-certificate-2)

[]()[]()  
# 证书链校验器的参数如何获取
 

可通过[getSubjectName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#getsubjectname)和[getPublicKey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#getpublickey)接口获取CASubject和CAPubKey的字节数据，然后将值传入CertChainValidationParameters。
