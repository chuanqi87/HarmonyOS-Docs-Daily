[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_hint_array)

[]()[]()  
# FIDO2_PublicKeyCredentialHintArray
 
 
[]()[]()
#### 概述

认证方式指示数组。
 
起始版本： 6.0.0(20)
 
相关模块： [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)
 
所在头文件： [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t [hintNum](#hintnum)  | 认证方式指示数目。 
 
 | [FIDO2_PublicKeyCredentialHint](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_publickeycredentialhint-1) * [hints](#hints)  | 认证方式指示列表。 
  
 
 
  
[]()[]()
#### 结构体成员变量说明

  
[]()[]()
#### [h2]hintNum

```cpp
uint32_t FIDO2_PublicKeyCredentialHintArray::hintNum
```
 
描述
 
认证方式指示数目。
 
  
[]()[]()
#### [h2]hints

```cpp
FIDO2_PublicKeyCredentialHint* FIDO2_PublicKeyCredentialHintArray::hints
```
 
描述
 
认证方式指示列表。
