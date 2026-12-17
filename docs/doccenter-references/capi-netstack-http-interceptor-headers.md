[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-interceptor-headers)

[]()[]()  
# OH_Http_Interceptor_Headers
 

```c
typedef struct OH_Http_Interceptor_Headers {
    char *data;
    struct OH_Http_Interceptor_Headers *next;
} OH_Http_Interceptor_Headers;
```
  
[]()[]()
#### 概述

定义拦截器的请求/响应头信息。
 
起始版本： 24
 
相关模块： [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)
 
所在头文件： [http_interceptor_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | char *data  | 拦截器请求/响应头信息。 
 
 | struct OH_Http_Interceptor_Headers *next  | 指向下一个头信息的指针。
