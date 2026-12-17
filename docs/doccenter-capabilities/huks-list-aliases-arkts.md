[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-list-aliases-arkts)

[]()[]()   
# 查询密钥别名集(ArkTS)
   
    
HUKS提供了接口供应用查询密钥别名集。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/fFkBF6hVRfStcI3dzE0pTA/note_3.0-zh-cn.png)      
      
轻量级智能穿戴不支持查询密钥别名集功能。
     
    
    
从API 23开始支持[群组密钥](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-group-key-overview)特性。
    
     []()[]()     
#### 开发步骤
     
      
-        
初始化密钥属性集，用于查询指定密钥别名集TAG。TAG仅支持[HUKS_TAG_AUTH_STORAGE_LEVEL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#hukstag)。
      
      
-        
调用接口[listAliases](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#hukslistaliases12)，查询密钥别名集。
      
     
     
```TypeScript
/*
 * 以下查询密钥别名集Promise操作使用为例
 */
import { huks } from '@kit.UniversalKeystoreKit';

async function testListAliases() {
  /* 1.初始化密钥属性集 */
  let queryProperties: Array<huks.HuksParam> = [
    {
      tag: huks.HuksTag.HUKS_TAG_AUTH_STORAGE_LEVEL,
      value: huks.HuksAuthStorageLevel.HUKS_AUTH_STORAGE_LEVEL_DE
    }
  ];
  let queryOptions: huks.HuksOptions = {
    properties: queryProperties
  };

  try {
    /* 2.查询密钥别名集 */
    let result: huks.HuksListAliasesReturnResult = await huks.listAliases(queryOptions);
    console.info(`promise: listAliases success, result = ${JSON.stringify(result)}`);
  } catch (error) {
    console.error(`promise: listAliases fail`);
    throw (error as Error);
  }
}
```
