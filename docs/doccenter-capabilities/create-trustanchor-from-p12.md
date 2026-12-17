[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/create-trustanchor-from-p12)

[]()[]()   
# 证书链校验时从PKCS #12文件构造TrustAnchor对象数组
   
    
证书链校验时从PKCS #12文件构造TrustAnchor对象数组。
    
     []()[]()     
#### 开发步骤
     
      
-        
导入[证书模块](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert)。
      
      
-        
基于现有的PKCS #12文件数据，调用[cert.createTrustAnchorsWithKeyStore()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#certcreatetrustanchorswithkeystore12)创建[X509TrustAnchor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#x509trustanchor11)数组对象，并返回结果。
      
     
     
```TypeScript
import { cert } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function test() {
  // ...
  try {
    let data = await cert.createTrustAnchorsWithKeyStore(p12Data, '123456');
    console.info('createTrustAnchorsWithKeyStore result: success, the num of result is :' + data.length);
  } catch (error) {
    let e: BusinessError = error as BusinessError;
    console.error(`createTrustAnchorsWithKeyStore failed, errCode: ${e.code}, message: ${e.message}`);
    // ...
  }
}
```
