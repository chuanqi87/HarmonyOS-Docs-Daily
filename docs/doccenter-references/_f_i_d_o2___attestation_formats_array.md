[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___attestation_formats_array)

[]()[]()  
# FIDO2_AttestationFormatsArray
 
 
[]()[]()
#### 概述

依赖方的数组可以使用此成员指定一个关于认证方使用的证明语句格式的首选项。
 
起始版本： 6.0.0(20)
 
相关模块： [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)
 
所在头文件： [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t [attestationFormatsNum](#attestationformatsnum)  | 认证器证明语句格式列表长度。取值范围：[0, 10]。 
 
 | char ** [attestationFormats](#attestationformats)  | 认证器证明语句格式列表。 
  
 
 
  
[]()[]()
#### 结构体成员变量说明

  
[]()[]()
#### [h2]attestationFormats

```cpp
char** FIDO2_AttestationFormatsArray::attestationFormats
```
 
描述
 
认证器证明语句格式列表。
 
  
[]()[]()
#### [h2]attestationFormatsNum

```cpp
uint32_t FIDO2_AttestationFormatsArray::attestationFormatsNum
```
 
描述
 
认证器证明语句格式列表长度。
