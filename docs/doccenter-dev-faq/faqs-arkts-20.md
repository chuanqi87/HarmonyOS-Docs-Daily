[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-20)

[]()[]()  
# 如何生成UUID的字符串
 

使用util工具的generateRandomUUID函数可以生成字符串类型的UUID，示例如下：
 
```ts
let uuid = util.generateRandomUUID(true);
console.info("RFC 4122 Version 4 UUID:" + uuid); // Output randomly generated UUID
```
 
参考链接
 
[util.generateRandomUUID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util#utilgeneraterandomuuid9)
