[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor_array)

[]()[]()  
# FIDO2_PublicKeyCredentialDescriptorArray
 
 
[]()[]()
#### 概述

PublicKey凭证描述符数组。
 
起始版本： 6.0.0(20)
 
相关模块： [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)
 
所在头文件： [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | uint32_t [allowCredentiallNum](#allowcredentiallnum)  | 允许凭证数目，最大为20。 
 
 | [FIDO2_PublicKeyCredentialDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_descriptor) * [allowCredentials](#allowcredentials)  | 认证凭据的附加参数列表。默认值为[]。 
  
 
 
  
[]()[]()
#### 结构体成员变量说明

  
[]()[]()
#### [h2]allowCredentiallNum

```cpp
uint32_t FIDO2_PublicKeyCredentialDescriptorArray::allowCredentiallNum
```
 
描述
 
允许凭证数目。
 
  
[]()[]()
#### [h2]allowCredentials

```cpp
FIDO2_PublicKeyCredentialDescriptor* FIDO2_PublicKeyCredentialDescriptorArray::allowCredentials
```
 
描述
 
认证凭据的附加参数列表。默认值为[]。
