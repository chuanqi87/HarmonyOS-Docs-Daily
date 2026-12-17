[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-har)

[]()[]()  
# 构建HAR
 

构建模式：鸿蒙电脑DevEco Studio默认提供debug和release两种构建模式，同时支持开发者自定义构建模式。
 
产物格式：构建出的HAR包产物分为包含源码的HAR、包含js中间码的HAR以及包含字节码的HAR三种产物格式。
 
DevEco Studio默认构建字节码HAR，用于提升发布产物的安全性。
 
[]()[]()
#### 使用约束

HAR自身的构建不建议引用本地模块，可能导致其他模块依赖该HAR包时安装失败，如果安装失败，需要在工程级oh-package.json5中配置[overrides](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-oh-package-json5#zh-cn_topic_0000001792256137_overrides)。
 
 
[]()[]()
#### 创建模块


- 新建工程，工程创建完成后，新建“Static Library”模块。模块创建方法可参考[添加模块](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-add-new-module)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/BBEDlGWWThy3J0aKcnV6gA/zh-cn_image_0000002820721257.png)
 



- 编写代码。


```txt
  library  // HAR根目录
  ├─libs  // 存放用户自定义引用的Native库，一般为.so文件
  └─src
  │   └─main
  │     ├─cpp
  │     │  ├─types  // 定义Native API对外暴露的接口  
  │     │  │  └─liblibrary  
  │     │  │      ├─index.d.ts
  │     │  │      └─oh-package.json5 
  │     │  ├─CMakeLists.txt  // CMake配置文件  
  │     │  └─napi_init.cpp  // C++源码文件
  │     └─ets  // ArkTS源码目录
  │     │  └─components
  │     │     └─MainPage.ets
  │     ├─resources  // 资源目录，用于存放资源文件，如图片、多媒体、字符串等  
  │     └─module.json5  // 模块配置文件，包含当前HAR的配置信息  
  ├─build-profile.json5  // Hvigor编译构建所需的配置文件，包含编译选项
  ├─hvigorfile.ts  // Hvigor构建脚本文件，包含构建当前模块的插件、自定义任务等
  ├─Index.ets  // HAR的入口文件，一般作为出口定义HAR对外提供的函数、组件等   
  └─oh-package.json5  // HAR的描述文件，定义HAR的基本信息、依赖项等
```
 



- 在oh-package.json5中“main”字段定义导出文件入口。若不设置“main”字段，默认以当前目录下Index.ets为入口文件，依据.ets>.ts>.js的顺序依次检索。以将ets/components/MainPage.ets文件设置为入口文件为例：


```ts
{
  "main": "./src/main/ets/components/MainPage.ets",
}
```
 



 
 
[]()[]()
#### 字节码HAR

默认产物是包含字节码的HAR包，其中包含abc字节码、资源文件、配置文件、readme、changelog声明文件、license证书文件，提升发布到ohpm中心仓产物的安全性。
 
字节码HAR包中包含的是编译后的abc字节码，当字节码HAR被其他应用模块(HAP/HSP)依赖时，执行应用模块的编译构建，不需要再对依赖的HAR进行语法检查和编译等操作，相比源码HAR，可以有效提升应用模块的编译构建效率，提高安全性，降低代码泄露的风险。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/GiD82u3LSgyIP6VYiqJc_Q/note_3.0-zh-cn.png) 

由于构建字节码HAR需要生成二进制的格式，所以单独构建字节码HAR会比构建非字节码HAR耗时更多。
 

 
 
[]()[]()
#### [h2]收益


- 字节码HAR可以降低代码泄露的风险，增加反编译获取代码逻辑的难度。

 

- 采用ArkTS/TS语言开发的字节码HAR，被HAP/HSP集成时，可以减少语法检查、转换的耗时，提高构建性能。

- 字节码HAR可以减少编译时node的进程占用，有效降低内存占用。

- 通过其他代码生成工具生成的js语言HAR包，编译构建成字节码HAR后，被HAP/HSP集成时，可以减少编译阶段处理的文件和代码数量，降低内存，提高构建性能。

 
 
[]()[]()
#### [h2]使用场景

从功能上来说所有的源码HAR包都可以按照任意顺序切换成字节码HAR。但是由于字节码HAR编译和集成的特点，按照推荐场景或顺序来逐步切换字节码HAR可能会获得比较好的性能、内存收益。以下场景中推荐切换使用字节码HAR：
 

- 适用于SDK厂商对外提供SDK，以及高安全的场景，字节码HAR可以降低源码泄露的风险。

- 采用multi-repo的开发模式，在被主工程合并集成时，所有依赖的HAR均可以发布成字节码HAR，从而提高主HAP的构建效率。

- 采用mono-repo的开发模式，工程中含有单个代码文件较大，或通过代码生成工具生成的代码量较大的ArkTS/TS/JS 的二方、三方SDK(HAR包)时，可考虑将这些HAR包构建成字节码HAR。

- 对内存要求较高的场景，可以通过切换字节码HAR，降低内存的占用。

- 通过ArkTS/TS/JS编写的HAR，且在依赖链条中处于较为底层的叶子节点，含有较少的源码依赖时，切换为字节码HAR会有较好的收益。

 
 
[]()[]()
#### [h2]约束条件


- 字节码HAR使用的依赖需要配置在本模块的oh-package.json5的dependencies或dynamicDependencies中，如果不配置，后续字节码HAR被集成时可能会出现运行时异常。如果出现异常，部分场景可通过在hvigor-config.json5中配置ohos.byteCodeHar.integratedOptimization后重新编译，具体请参考[编译行为差异说明](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-dependencies#section957371853712)。

- 字节码HAR的oh-package.json5中配置的依赖名和依赖包的包名（即包内oh-package.json5中的name）需要保持一致。

- 依赖字节码HAR包时，该工程的build-profile.json5中的[useNormalizedOHMUrl](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-profile-app#section13181758123312)必须设置为true。

- HAP/HSP/HAR依赖字节码HAR包时，HAP/HSP/HAR的oh-package.json5中配置的依赖名和字节码HAR包的oh-package.json5中的name需要保持一致。

- HAP/HSP/HAR代码中import使用字节码HAR包时，`import xxx from 'yyy'`的依赖名yyy要和本模块oh-package.json5中配置的依赖名保持一致（包括大小写）。

- 依赖字节码HAR包时，字节码HAR的compatibleSdkVersion不能大于工程的compatibleSdkVersion。

 
 
[]()[]()
#### [h2]操作步骤


- 将工程级build-profile.json5的useNormalizedOHMUrl设置为true。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/BwYHvif-SXCkwFl-HxLcJw/note_3.0-zh-cn.png) 

工程级build-profile.json5中useNormalizedOHMUrl字段默认为true，byteCodeHar缺省默认值为true。
 

 
```json5
{
  "app": {
    "products": [
      {
         "buildOption": {
           "strictMode": {
             "useNormalizedOHMUrl": true
           }
         }
      }
    ]
  }
}
```
 



- 在HAR模块的build-profile.json5中，将byteCodeHar设置为true。


```json5
{
  "buildOption": {
    "arkOptions": {
      "byteCodeHar": true
    }
  }
}
```
 



- 点击DevEco Studio界面上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/cKas5T2BRvyFO2H3_1PNGQ/zh-cn_image_0000002792001284.png)右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/neMWLD66SDyeH3IqjUrH2g/zh-cn_image_0000002791841312.png)，选择Product配置 > 构建模式。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/L49qzQhRQXitDUMDum_YLQ/zh-cn_image_0000002820721265.png)
 



- （可选）在构建模式为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[混淆加固](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)。


```json5
{
  "apiType": "stageMode",
  "buildOption": {
  },
  "buildOptionSet": [
    {
      "name": "release",
      "arkOptions": {
        // 混淆相关参数
        "obfuscation": {
          "ruleOptions": {
            // true表示进行混淆，false表示不进行混淆。
            "enable": true,
            // 混淆规则文件
            "files": [
              "./obfuscation-rules.txt"
            ]
          },
          // consumerFiles中指定的混淆配置文件会在构建依赖这个library的工程或library时被应用
          "consumerFiles": [
            "./consumer-rules.txt"
          ]
        }
      },
    },
  ],
  "targets": [
    {
      "name": "default"
    }
  ]
}
```
 



- （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。


```json5
"buildOption": {
  "packingOptions": {
    "asset": {
      "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
      "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
    }
  }
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/GXC-Y1N0Th2p1VhVmBLAyg/note_3.0-zh-cn.png) 


- 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。

- 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。

 

 



- 选中HAR模块的根目录，点击鼠标右键 > 构建模块启动构建。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/lIKOl-f_Tve6YdeEiqN-Mg/note_3.0-zh-cn.png) 

若修改了HAR模块级oh-package.json5文件的version字段，请先执行构建 > 清理项目操作，再重新进行构建。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/rCqtUD0TTKmZFH-4EwkIrA/zh-cn_image_0000002820681259.png)
 
构建完成后，build目录下生成HAR包产物。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/82ToTjfJSPWfP4szy9i6aw/zh-cn_image_0000002820721263.png)
 
HAR包产物解压后，结构如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/-jN2IkrFSumMLAEN0hVlQA/zh-cn_image_0000002792001292.png)
 



 
 
[]()[]()
#### 源码HAR

 
[]()[]()
#### [h2]以debug模式构建

产物是包含源码的HAR包，其中包含源码、资源文件以及配置文件等，方便开发者进行本地调测，不包含build、node_modules、oh_modules、.cxx、.preview、.hvigor、.gitignore、.ohpmignore、.gitignore/.ohpmignore中配置的文件、cpp工程的CMakeLists.txt。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/mXI4SCgkRCWg5PjsBvIzng/note_3.0-zh-cn.png) 


- 源码HAR包中包含源代码，请谨慎分发，避免造成源代码泄露。

 

 

- 在HAR模块的build-profile.json5中，将byteCodeHar设置为false。


```json5
{
  "buildOption": {
    "arkOptions": {
      "byteCodeHar": false
    }
  }
}
```
 



- 点击DevEco Studio界面上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/AkT7AjoeS-axCbXyQ5dnPg/zh-cn_image_0000002820681255.png)右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/EH0MxJqGS3yUeTX_vT3RvA/zh-cn_image_0000002791841322.png)，选择Product配置，构建模式选择debug。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/5krlLp3hQCKpFyxhuRP5sw/zh-cn_image_0000002791841314.png)
 



- （可选）若部分工程源文件无需构建到HAR包中，可在模块目录下新建.ohpmignore文件，或者在模块目录下的.gitignore文件中，配置打包时要忽略的文件，.ohpmignore文件中支持正则表达式写法，.gitignore文件中支持glob语法。DevEco Studio构建时将过滤掉.ohpmignore或.gitignore文件中所包含的文件/文件夹。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/67Leeda-RgmcsSlUrlX4WA/zh-cn_image_0000002820681247.png)
 



- （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。配置include或exclude字段后，.gitignore和.ohpmignore文件将不再生效。


```json5
"buildOption": {
  "packingOptions": {
    "asset": {
      "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
      "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
    }
  }
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/-P80LdwFQ-ymcavPkav6sQ/note_3.0-zh-cn.png) 


- 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。

- 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。

 

 



- 选中HAR模块的根目录，点击鼠标右键 > 构建模块启动构建。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/YDEjD6BFT2-lSCnSaZ5e0A/note_3.0-zh-cn.png) 

若修改了HAR模块级oh-package.json5文件的version字段，请先执行构建 > 清理项目操作，再重新进行构建。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/kZ78W1RkRp-rcFydZOJReg/zh-cn_image_0000002791841310.png)
 
构建完成后，build目录下生成HAR包产物。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/oaycJ6D8TQSnxh4xx7o44g/zh-cn_image_0000002820721255.png)
 
HAR包产物解压后，结构如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/g-Tvw5IWS5eK8wDT0d4XgA/zh-cn_image_0000002791841318.png)
 



 
 
[]()[]()
#### [h2]以release模式构建

DevEco Studio默认不开启混淆，以release模式构建时，构建产物和debug模式相同，请参考[以debug模式构建](#section197792874110)。
 
为保护代码资产，建议开启混淆，开启后，构建产物是包含js中间码的HAR包，其中包含源码混淆后生成的js中间码文件、资源文件、配置文件、readme、changelog声明文件、license证书文件，用于发布到ohpm中心仓。
 

- 在HAR模块的build-profile.json5中，将byteCodeHar设置为false。


```json5
{
  "buildOption": {
    "arkOptions": {
      "byteCodeHar": false
    }
  }
}
```
 



- 点击DevEco Studio界面上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/FjkXIOnQTy-5sduOdUTiyg/zh-cn_image_0000002792001298.png)右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/t7hAG2dNQLmLoWp4dWdhvA/zh-cn_image_0000002791841320.png)，选择Product配置，构建模式选择release。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/ogovYWEqTQKjGjVc3TkkQQ/zh-cn_image_0000002820721259.png)
 



- 在构建模式为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[混淆加固](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)。


```json5
{
  "apiType": "stageMode",
  "buildOption": {
  },
  "buildOptionSet": [
    {
      "name": "release",
      "arkOptions": {
        // 混淆相关参数
        "obfuscation": {
          "ruleOptions": {
            // true表示进行混淆，false表示不进行混淆。
            "enable": true,
            // 混淆规则文件
            "files": [
              "./obfuscation-rules.txt"
            ]
          },
          // consumerFiles中指定的混淆配置文件会在构建依赖这个library的工程或library时被应用
          "consumerFiles": [
            "./consumer-rules.txt"
          ]
        }
      },
    },
  ],
  "targets": [
    {
      "name": "default"
    }
  ]
}
```
 



- （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。


```json5
"buildOption": {
  "packingOptions": {
    "asset": {
      "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
      "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
    }
  }
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/2bJS5SecSImH_E00Ngn5NA/note_3.0-zh-cn.png) 


- 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。

- 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。

 

 



- 选中HAR模块的根目录，点击鼠标右键 > 构建模块启动构建。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/FtEeCBOORZWt32x3ist_ng/note_3.0-zh-cn.png) 

若修改了HAR模块级oh-package.json5文件的version字段，请先执行构建 > 清理项目操作，再重新进行构建。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/b4UlCMVGT9ST_5NERaxufw/zh-cn_image_0000002792001294.png)
 
构建完成后，build目录下生成HAR包产物。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/l3bzhsTbTKaL70fmT8sXnQ/zh-cn_image_0000002820681249.png)
 
HAR包产物解压后，结构如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/7vt6PjAVTySt23rDaaCQIQ/zh-cn_image_0000002792001290.png)
 



 
 
[]()[]()
#### 多HAR合并打包

SDK厂商在对外发布SDK（HAR包）时，有时需要隐藏内部实现细节及依赖，仅暴露必要的接口。Hvigor支持将字节码HAR及其所有依赖合并打包，生成一个无外部依赖、可直接使用的独立HAR包。
 
 
[]()[]()
#### [h2]配置方法

在HAR模块的build-profile.json5文件中，配置bundle字段可以实现多HAR合并打包的能力。bundle下包含bundledDeclare和bundledAllDependencies两个字段，是[bundledDependencies](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-profile#section8368152412552)的增强版。使用时，不能同时配置bundle和bundledDependencies。
 
```json5
// HAR模块build-profile.json5
"buildOption": {
  "arkOptions": {
    "bundle": {
      "bundledDeclare": true,
      "bundledAllDependencies": true
    }
  }
}
```
  

表1 bundle字段说明
 | 
字段名称
   | 
类型
   | 
可选/必选
   | 
含义
  
  
 | 
bundledDeclare
   | 
布尔值
   | 
可选
   | 
构建字节码HAR或HSP时，是否生成bundle化的声明文件。
 

- true：生成。

- false（缺省默认值）：不生成。

 
 说明： 

bundledDeclare开启后，产物HAR中，默认只会生成oh-package.json5中main字段和oh-exports字段所指向源码文件的声明文件。如未配置oh-exports字段，则只生成main字段源码的声明文件。
 

  
 
 | 
bundledAllDependencies
   | 
布尔值
   | 
可选
   | 
构建字节码HAR时，是否将所有依赖打包到产物中。
 

- true：打包。

- false（缺省默认值）：不打包。

  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/-HKrah-PSn2mFdMWux8MLA/note_3.0-zh-cn.png) 


- bundledAllDependencies会将dependencies和dynamicDependencies所有依赖都打包，而bundledDependencies只会将dependencies和dynamicDependencies依赖的源码HAR打包。

- bundledAllDependencies为true，devDependencies中配置的HAR包的资源/so不会打包。

- bundledAllDependencies为true，bundledDeclare也必须配置为true。

- bundledAllDependencies为true，且hvigor-config.json5的ohos.byteCodeHar.integratedOptimization为true时，工程级oh-package.json5中的本地模块依赖的资源/so不会打包。

- bundledAllDependencies为true，依赖中不支持配置HSP类型的依赖。

- bundledAllDependencies为true，若依赖没有被调用，则最终会被裁剪，不会打包到最终的HAR中。

 

 
 
[]()[]()
#### [h2]使用效果说明

关于bundledDeclare字段的使用效果，示例代码如下：
 
```json5
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```
 

```ets
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```
 
 

- bundledDeclare不配置，或配置为false时，编译的字节码HAR或者编译HSP生成的HAR中的声明文件如下：
```ets
// Index.d.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```
 

- 配置bundledDeclare为true后编译：
```ets
// Index.d.ets
export declare function live(game: string): void;
export declare function shop(product: string): void;
```
 

 

 
关于bundledAllDependencies字段的使用效果，示例代码如下，以live模块为例：
```json5
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```
 
 

```ets
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```
 
 
将bundledAllDependencies配置为true（此时bundledDeclare也必须配置为true）编译，除了Index.d.ets会被bundle合并外，依赖的shop源代码文件也会被合并到live的modules.abc中，资源文件/so文件也会合并打包到live包中。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/pGq8r8KWSOe-R2Y2JLLmzw/zh-cn_image_0000002820681253.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/TqGFauv4TsaKCQdkrhEYbQ/zh-cn_image_0000002792001288.png)
 

 
配置bundledAllDependencies为true后，HAR包的oh-package.json5中的dependencies也会被消除：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/p14GILRoTvmywBMQK9mMkA/zh-cn_image_0000002820681257.png)
