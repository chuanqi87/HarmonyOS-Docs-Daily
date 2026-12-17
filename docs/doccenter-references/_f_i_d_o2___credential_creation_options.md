[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___credential_creation_options)

[]()[]()  
# FIDO2_CredentialCreationOptions
 
 
[]()[]()
#### 概述

凭据请求的选项。
 
起始版本： 6.0.0(20)
 
相关模块： [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)
 
所在头文件： [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)
 
  
[]()[]()
#### 汇总

  
[]()[]()
#### [h2]成员变量
 


 | 名称  | 描述 
  
 | [FIDO2_CredentialMediationRequirement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_credentialmediationrequirement-1) [mediation](#mediation)  | 该操作是否需要用户参与。 
 
 | [FIDO2_PublicKeyCredentialCreationOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_creation_options) [publicKey](#publickey)  | publicKey凭证请求的选项。 
  
 
 
  
[]()[]()
#### 结构体成员变量说明

  
[]()[]()
#### [h2]mediation

```cpp
FIDO2_CredentialMediationRequirement FIDO2_CredentialCreationOptions::mediation
```
 
描述
 
操作是否需要用户参与。
 
  
[]()[]()
#### [h2]publicKey

```cpp
FIDO2_PublicKeyCredentialCreationOptions FIDO2_CredentialCreationOptions::publicKey
```
 
描述
 
publicKey凭证请求的选项。
