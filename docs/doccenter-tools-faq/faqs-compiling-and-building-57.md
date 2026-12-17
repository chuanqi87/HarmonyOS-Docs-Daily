[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-57)

[]()[]()  
# 怎样在编译配置中设置excludes文件
 

在模块级build-profile.json5中如下进行配置：
 
```json
"nativeLib": {
  "debugSymbol": {
    "strip": true,
    "exclude": [
      "**/3.so"
    ]
  }
},
```
