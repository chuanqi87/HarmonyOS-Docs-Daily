[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)

[]()[]()  
# 发布应用到AGC
 

HarmonyOS通过数字证书（.cer文件）和Profile文件（.p7b文件）等签名信息来保证应用/元服务的完整性，应用/元服务上架到AppGallery Connect（AGC）必须通过签名校验。因此，开发者需要使用发布证书和Profile文件对应用/元服务进行签名后才能发布。
 
开发者需要准备签名所需的密钥、证书请求文件、发布证书、Profile文件等，在DevEco Studio中完成手动签名和编译构建，然后将生成的软件包上传到AGC。
 
从26.0.0版本开始，DevEco Studio会在软件包上传至AGC时统一进行签名：无论应用/元服务此前是否已签名，均会重新签名，支持使用AGC自动生成的[云管理证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cloud-cert-0000002572233173)，也支持使用开发者自行创建的证书。
 
从26.0.1版本开始，使用DevEco Studio上传软件包至AGC时，可选择重新签名或不重新签名。重新签名支持使用AGC自动生成的[云管理证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cloud-cert-0000002572233173)，也支持使用开发者自行创建的证书。
 
[]()[]()
#### 约束与限制

使用Beta版本的DevEco Studio开发的应用无法上架应用市场，仅可用于本地开发调测。如有应用上架的诉求，请使用Release版本进行开发。
 
 
[]()[]()
#### 发布流程

开发者完成HarmonyOS应用/元服务开发后，需要将应用/元服务打包成App Pack（.app文件），用于上架到AppGallery Connect。发布应用/元服务的流程如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/5-mCMbVQRbiDXnH__PksTg/zh-cn_image_0000002839099123.png)
 
 
[]()[]()
#### 准备签名文件

 
[]()[]()
#### [h2]生成密钥和证书请求文件

HarmonyOS应用/元服务通过数字证书（.cer文件）和Profile文件（.p7b文件）来保证应用/元服务的完整性。在申请数字证书和Profile文件前，需要提前生成密钥（存储在格式为.p12的密钥库文件中）和证书请求文件（.csr文件）。
 
基本概念

- 密钥：包含非对称加密中使用的公钥和私钥，存储在密钥库文件中，格式为.p12，公钥和私钥对用于数字签名和验证。

- 证书请求文件：格式为.csr，全称为Certificate Signing Request，包含密钥对中的公钥和公共名称、组织名称、组织单位等信息，用于向AppGallery Connect申请数字证书。

- 数字证书：格式为.cer，由AppGallery Connect颁发。

- Profile文件：格式为.p7b，包含HarmonyOS应用/元服务的包名、数字证书信息、描述应用/元服务允许申请的证书权限列表，以及允许应用/元服务调试的设备列表（如果应用/元服务类型为Release类型，则设备列表为空）等内容，每个应用/元服务包中均必须包含一个Profile文件。

 
 
当前支持通过DevEco Studio和[CertificateTool](#section72897415171)两种方式生成密钥和证书请求文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/_MOE7fSWRz6YdY8euX2OJw/note_3.0-zh-cn.png) 

CertificateTool生成密钥和证书请求文件的操作界面与DevEco Studio 6.1.0 Beta2及以上版本一致，文档以DevEco Studio进行说明。
 
使用CertificateTool生成时，操作界面中各选项的含义和填写要求请参考DevEco Studio 6.1.0 Beta2及以上版本。
 

 
DevEco Studio 6.1.0 Beta2及以上版本
 

- 在主菜单栏单击Build > Generate Key and CSR。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Eo0FICL8QJmWIartcf3zQw/note_3.0-zh-cn.png) 

如果本地已有对应的密钥，无需新生成密钥，可以在Generate Key界面中单击下方的Skip跳过密钥生成过程，直接使用已有密钥生成证书请求文件。
 

 



- 填写密钥库文件，若已有密钥库文件（存储有密钥的.p12文件），单击Select an existing key进行选择。下面以新创建密钥库文件为例进行说明。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/fqH-OUc0QcaZjzmhqzZG8A/zh-cn_image_0000002839179127.png)
 



- 在Generate Key窗口，填写密钥库信息后，点击Next。



- Keystore Name：填写p12文件名称，仅允许包含字母、数字、下划线（_）、中划线（-）、句点（．）。

- Select file save path：设置密钥库文件存储路径。

- Key store Password：设置密钥库密码，必须由大写字母、小写字母、数字和特殊符号中的两种以上字符的组合，长度至少为8位。请记住该密码，后续签名配置需要使用。

- Confirm password：再次输入密钥库密码。

- Alias：密钥别名。请记住该别名，后续签名配置需要使用。

- Advance Setting：密钥库文件的高级设置，选填。

- Validity(years)：选填，证书有效期，建议设置为25年及以上，覆盖应用/元服务的完整生命周期。

- First and last name：选填，通用名称，可填写应用名称或开发者姓名等。

- Organizational unit：选填，组织单位，可填写部门名称或个人开发等。

- Organization：选填，组织名称，可填写公司全称或开发者姓名等。

- City or locality：选填，城市或地区。

- State or province：选填，州或省。

- Country code(XX)：选填，[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/zB75659KSaC4m6ef1p31UQ/note_3.0-zh-cn.png) 

First and last name、Organizational unit、Organization、City or locality、State or province填写要求小于64个字符，不可使用双引号（"）、单引号（`）、斜杠（\）。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/qgAM-QC9RZyypLdxldHFOg/zh-cn_image_0000002810979224.png)
 



- 在Generate Certificate Request File (CSR)窗口，设置CSR文件名和CSR文件存储路径后，点击Finish。



- CSR File Name：填写CSR文件名称，仅允许包含字母、数字、下划线（_）、中划线（-）、句点（．）。

- Select file save path：设置CSR文件存储路径。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/plV0u4m8SVm0p5jQtmYtww/zh-cn_image_0000002811139220.png)
 



- 创建CSR文件成功，可以在存储路径下获取生成的密钥库文件（.p12）、证书请求文件（.csr）。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/NRO7S806RHyO-urOZfrDiA/zh-cn_image_0000002839099125.png)
 



 

 
DevEco Studio 6.1.0 Beta2以下版本
 

- 在主菜单栏单击Build > Generate Key and CSR。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/GcaRro8CQUmcDye93pJGug/note_3.0-zh-cn.png) 

如果本地已有对应的密钥，无需新生成密钥，可以在Generate Key界面中单击下方的Skip跳过密钥生成过程，直接使用已有密钥生成证书请求文件。
 

 



- 在Key Store File中，可以单击Choose Existing选择已有的密钥库文件（存储有密钥的.p12文件）；如果没有密钥库文件，单击New进行创建。下面以新创建密钥库文件为例进行说明。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/zywsAn65QzCvEAs0YEeifg/zh-cn_image_0000002839179129.png)
 



- 在Create Key Store窗口中，填写密钥库信息后，单击OK。



- Key Store File：设置密钥库文件存储路径，并填写p12文件名。

- Password：设置密钥库密码，必须由大写字母、小写字母、数字和特殊符号中的两种以上字符的组合，长度至少为8位。请记住该密码，后续签名配置需要使用。

- Confirm Password：再次输入密钥库密码。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/bUzm_PuuTAuz38ndjYHPeg/zh-cn_image_0000002810979226.png)
 



- 在Generate Key and CSR界面中，继续填写密钥信息后，单击Next。



- Alias：必填，别名，用于标识密钥名称。请记住该别名，后续签名配置需要使用。

- Password：必填，密码，与密钥库密码保持一致，无需手动输入。

 

- Validity(years)：选填，证书有效期，建议设置为25年及以上，覆盖应用/元服务的完整生命周期。

- First and last name：选填，通用名称，可填写应用名称或开发者姓名等。字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。

- Organizational unit：选填，组织单位，可填写部门名称或个人开发等。字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。

- Organization：选填，组织名称，可填写公司全称或开发者姓名等。字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。

- City or locality：选填，城市或地区。字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。

- State or province：选填，州或省。字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。

- Country code(XX)：选填，[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/3IDST862RBG4RAKlK-29JQ/note_3.0-zh-cn.png) 

First and last name、Organizational unit、Organization、City or locality、State or province要求：字符长度为（0，64），且不可使用（双引号）"、（斜杠）\、（反引号）`。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/6AZ5JU9zSMW9N2fmq2aw4A/zh-cn_image_0000002811139222.png)
 



- 在Generate Key and CSR界面，设置CSR文件存储路径和CSR文件名。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/YcUEhC1gTXOkKEcfg0bU4Q/zh-cn_image_0000002839099127.png)
 



- 单击OK按钮，创建CSR文件成功，可以在存储路径下获取生成的密钥库文件（.p12）和证书请求文件（.csr）。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/KErfAF-oQ22fTB5UrGmaUg/zh-cn_image_0000002839179131.png)
 



 
 
[]()[]()
#### [h2]申请发布证书和发布Profile文件


- 创建HarmonyOS应用/元服务。在AGC中创建一个HarmonyOS应用/元服务，用于申请发布证书和Profile文件，具体请参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)和[创建元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-atomic-service-0000002247795706)。

- 申请发布证书和发布Profile文件。在AGC中申请、下载发布证书和Profile文件，具体请参考[申请发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-cert-0000002283336729)和[申请发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)。

- 申请完发布证书和发布Profile文件后，请在DevEco Studio中进行签名。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/WdIDLKHoTWGz2sJ5LTOWiQ/note_3.0-zh-cn.png) 


- 如果是本地安装应用的签名，需要[申请Developer ID证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-developerid-cert-0000002794640291)和[Developer ID发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-developerid-profile-0000002765044148)。

- 如果申请元服务的签名证书，在“创建应用”操作时，“是否元服务”选项请选择“是”。

- 使用发布证书和发布Profile文件进行手动签名，只能用来打包应用上架，不能用来运行调试工程。

 

 

 
 
[]()[]()
#### 配置签名信息

使用制作的私钥（.p12）文件、在AppGallery Connect中申请的证书（.cer）文件和Profile（.p7b）文件，在DevEco Studio配置工程的签名信息，构建携带发布签名信息的APP。
 
在File > Project Structure > Project > Signing Configs > default界面中，取消勾选“Automatically generate signature”和“Associate with registered application”，分别配置密钥(.p12文件)、Profile(.p7b文件)和数字证书(.cer文件)的路径等信息。

- Store File：选择密钥库文件，文件后缀为.p12。

- Store Password：输入密钥库密码。

- Key Alias：输入密钥的别名信息。

- Key Password：输入密钥的密码。

- Sign Alg：签名算法，固定为SHA256withECDSA。

- Profile File：选择申请的发布Profile文件，文件后缀为.p7b。

- Certpath File：选择申请的发布数字证书文件，文件后缀为.cer。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/kZEEcLLYTqWUNUYlvGebTw/zh-cn_image_0000002810979228.png)
 
设置完签名信息后，单击OK进行保存，然后使用DevEco Studio生成APP，请参考[编译构建.app文件](#section11797175915103)。
 
 
[]()[]()
#### 编译构建.app文件

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/cftP170_S5Sl37MIr3kGwg/notice_3.0-zh-cn.png) 

应用上架时，要求应用包类型为Release类型。
 

 

- 单击Build > Build Hap(s)/APP(s) > Build APP(s)，等待编译构建生成应用包。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/_3M5GB6-RCyV7CGSG5ec0w/note_3.0-zh-cn.png) 

构建模式是<Default>时，构建APP包，默认Release模式；构建HAP/HSP/HAR包，默认Debug模式。更多说明请参考[构建模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section192461528194916)。
 

 



- 编译构建完成后，可以在工程目录build > outputs > {product}下，获取应用包。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/ahb_pfYpQUSm35aGG6LrGg/zh-cn_image_0000002811139224.png)
 



 
 
[]()[]()
#### 上传软件包

开发者可通过[AppGallery Connect上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368)，也可通过DevEco Studio上传软件包。从DevEco Studio 5.0.5.200版本开始，支持在DevEco Studio内上传应用软件包。
 
 
[]()[]()
#### [h2]26.0.1及以上版本

约束与限制
 

- 该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

- 该功能将会把您的应用包传至AppGallery Connect用于测试或上架。为了您的信息安全，请勿上传带有个人敏感信息的数据（如密码、源代码、私钥、调试安装包、业务日志等信息）。

- 仅支持上传工程build/outputs目录下的软件包，上传前请确保工程已构建App包。

 
操作步骤
 

- 在DevEco Studio菜单栏，点击Build > Upload Product。若未登录，请点击Sign in登录华为开发者账号。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/SnBpz81gTCC6IGivpJaKMA/zh-cn_image_0000002839099129.png)
 



- 登录成功后，返回DevEco Studio进入软件包上传界面，确认用户名称和团队信息，在当前工程已构建的App包列表中选择需要上传的软件包，点击Distribute App开始上传。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Q4Mn_VQvSROVLM14Zrg-1Q/zh-cn_image_0000002839179133.png)
 



- 选择所需的上传类型，上传类型包含AppGallery Connect、Testing Only、Custom三种，然后点击Next。



- AppGallery Connect：将软件包上传到AGC用于测试和发布，同时上传符号表信息。

- Testing Only：将软件包上传到AGC用于测试，同时上传符号表信息。

- Custom：自定义上传配置。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/lWOJqeBgSi6-5jQBGhvCsg/zh-cn_image_0000002810979230.png)
 



- 检查应用是否已在AGC注册或关联待发布的应用，未注册或未关联待发布的应用可在DevEco Studio中创建或关联。



- 应用未在AGC注册，在窗口中配置应用名称、应用包名等信息，创建应用和发布应用，点击Next。

- Project：项目名称，可创建新项目或选择团队已有项目。

- App type：应用类型，从软件包中获取。

- App name：应用名称。

- App package name：应用包名，从软件包中获取。

- App category：应用分类。

- Device Type：设备类型。

- Language：默认语言。

 
各选项更多说明请参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/sFcAjMFZQj2sVrB0J_q3KA/zh-cn_image_0000002811139226.png)
 

- 应用在AGC已注册但未关联创建待发布的应用，在窗口中配置App name（应用名称）、App package name（应用包名）、Device Type（设备类型）、Language（默认语言），点击Next，会同步在AGC上关联创建待发布的应用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/JcgMpHoeRHytfgZJbn1r3Q/zh-cn_image_0000002839099131.png)
 

- 应用已在AGC注册并且已关联创建待发布的应用，选择AppGallery Connect或Testing Only的上传类型，会跳转至[步骤5](#li9394131015012)选择软件包签名方式；选择Custom上传类型，会跳转至[步骤6](#li107347590213)配置软件包的使用场景。

 



- []()[]()选择软件包签名方式。



- Auto-sign and upload：使用云管理证书和Profile，对应用重新签名后，上传至AGC。点击Next，会跳转至[步骤9](#li1622222093211)查看软件包上传结果。

- Upload directly to AppGallery Connect：不对应用重新签名，直接上传至AGC。点击Next，会跳转至[步骤8](#li237845911450)检查软件包信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/_JXzG1xaT66Mx-711N9mbQ/zh-cn_image_0000002839179135.png)
 



- []()[]()配置软件包的使用场景，然后点击Next。



- Upload to AppGallery Connect for test and publish：上传的软件包用于测试和发布。

- Upload to AppGallery Connect for test：上传的软件包用于测试。

- Re-sign：对软件包重新签名。

- Manage Build Version：自动管理构建版本，Build Version值由AGC计算后更新。仅当勾选Re-sign选项时，可配置。

- Upload Symbol table：上传符号表。

 

 
若未勾选Re-sign，点击Next会跳转至[步骤8](#li237845911450)检查软件包信息；若勾选Re-sign，点击Next会跳转至[步骤7](#li3921152121718)进入签名配置界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/PnowkcQVQ8-CvPi25C6_zw/zh-cn_image_0000002810979232.png)
 



- []()[]()选择签名管理方式。



- Automatically manage signing：自动管理签名，使用云管理证书和Profile，对应用重新签名。

- Manually manage signing：手动管理签名，开发者自行配置签名信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/0EypbUYKTdGoKuey2OPB4g/zh-cn_image_0000002811139228.png)
 
手动管理签名时，在Distribution Certificate选择Create Certificate（创建证书）或Import Certificate（导入证书），在Distribution Profile选择Import Profile（导入Profile）或Download Profile（下载Profile）。

- 创建或导入证书
创建证书，操作界面如下，各选项含义和填写要求请参考[生成密钥和证书请求文件](#section1079214271414)。创建完成后，在AGC申请[发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)。
 
导入证书，则需要导入本地已有的密钥库文件（.p12的密钥库文件）和证书（.cer文件）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/jBtCpQV0RNSIhMG1ooP12Q/zh-cn_image_0000002839099133.png)
 

- 导入或下载Profile
导入Profile，在本地选择与证书匹配的.p7b文件，或在AGC下载Profile后导入。
 
下载Profile，开发者可以选择.p7b文件，选择后会从AGC下载到本地。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/bPubUjcLTRSm0sx6pFeeYw/zh-cn_image_0000002839179137.png)
 

 
 



- []()[]()检查软件包信息后，点击Upload上传软件包。


如果[步骤6](#li107347590213)勾选Re-sign并签名成功，在选择的软件包路径下会生成后缀为re-signed.app的软件包。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/rUD7oHm0RtaPfXGrRL1BYg/zh-cn_image_0000002810979234.png)
 



- []()[]()上传软件包成功后，点击AppGallery Connect可进入AGC查看软件包上传记录和检测结果，具体请参考[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368)。点击OK，关闭上传页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/E4PokjCgS4OCF-3vHg6wJg/zh-cn_image_0000002811139230.png)
 



 
 
[]()[]()
#### [h2]26.0.0版本

约束与限制
 

- 该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

- 该功能将会把您的应用包传至AppGallery Connect用于测试或上架。为了您的信息安全，请勿上传带有个人敏感信息的数据（如密码、源代码、私钥、调试安装包、业务日志等信息）。

- 仅支持上传工程build/outputs目录下的软件包，上传前请确保工程已构建App包。

 
操作步骤
 

- 在DevEco Studio菜单栏，点击Build > Upload Product。若未登录，请点击Sign in登录华为开发者账号。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/WmLa9IaET6yvAGc-TKbJFQ/zh-cn_image_0000002839099135.png)
 



- 登录成功后，返回DevEco Studio进入软件包上传界面，确认用户名称和团队信息，在当前工程已构建的App包列表中选择需要上传的软件包，点击Distribute App开始上传。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/l3MLEXTKRli5ZnKY90Oqow/zh-cn_image_0000002839179139.png)
 



- 选择所需的上传类型，上传类型包含AppGallery Connect、Testing Only、Custom三种，然后点击Next。



- AppGallery Connect：使用云管理证书和Profile，对应用重新签名；将软件包上传到AGC用于测试和发布，同时上传符号表信息。

- Testing Only：使用云管理证书和Profile，对应用重新签名；将软件包上传到AGC用于测试，同时上传符号表信息。

- Custom：自定义上传配置。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/tNnDkIC5TCSui-eIoiLDug/zh-cn_image_0000002810979236.png)
 



- 检查应用是否已在AGC注册或关联待发布的应用，未注册或未关联待发布的应用可在DevEco Studio中创建或关联。



- 应用未在AGC注册，在窗口中配置应用名称、应用包名等信息，创建应用和发布应用，点击Next。

- Project：项目名称，可创建新项目或选择团队已有项目。

- App type：应用类型，从软件包中获取。

- App name：应用名称。

- App package name：应用包名，从软件包中获取。

- App category：应用分类。

- Device Type：设备类型。

- Language：默认语言。

 
各选项更多说明请参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/u0-BGibGT46wA3nvB2IQlg/zh-cn_image_0000002811139232.png)
 

- 应用在AGC已注册但未关联创建待发布的应用，在窗口中配置App name（应用名称）、App package name（应用包名）、Device Type（设备类型）、Language（默认语言），点击Next，会同步在AGC上关联创建待发布的应用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/LFqIKb2KRbORAy8Lo4Hm0g/zh-cn_image_0000002839099137.png)
 

- 应用已在AGC注册并且已关联创建待发布的应用，选择AppGallery Connect或Testing Only的上传类型，会跳转至[步骤8](#li2176112416131)查看软件包上传结果；选择Custom上传类型，进入下一步配置软件包的使用场景。

 



- 选择Custom上传类型，点击Next，进入签名配置界面。使用场景如下：



- Upload to AppGallery Connect for test and publish：上传的软件包用于测试和发布。

- Upload to AppGallery Connect for test：上传的软件包用于测试。

- Upload Symbol table：上传符号表。

- Manage Build Version：自动管理构建版本，Build Version值由AGC计算后更新。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/B0xGD4G-S_2ZrUQWVGF9kw/zh-cn_image_0000002839179141.png)
 



- 选择签名管理方式。



- Automatically manage signing：自动管理签名，使用云管理证书和Profile，对应用重新签名。

- Manually manage signing：手动管理签名，开发者自行配置签名信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/pr8Fn8wIS_aCKsijdVPbOQ/zh-cn_image_0000002810979238.png)
 
手动管理签名时，在Distribution Certificate选择Create Certificate（创建证书）或Import Certificate（导入证书），在Distribution Profile选择Import Profile（导入Profile）和Download Profile（下载Profile）。

- 创建或导入证书
创建证书，操作界面如下，各选项含义和填写要求请参考[生成密钥和证书请求文件](#section1079214271414)。创建完成后，在AGC申请[发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)。
 
导入证书，则需要导入本地已有的密钥库文件（.p12的密钥库文件）和证书（.cer文件）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/E0-0pGBOR7a7m3c397TlEA/zh-cn_image_0000002811139234.png)
 

- 导入或下载Profile
导入Profile，在本地选择与证书匹配的.p7b文件，或在AGC下载Profile后导入。
 
下载Profile，开发者可以选择.p7b文件，选择后会从AGC下载到本地。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ASiMffRCRROi6_BMAdoSiQ/zh-cn_image_0000002839099139.png)
 

 
 



- 签名成功后，在选择的软件包路径下会生成"re-signed.app"为后缀的软件包，检查软件包信息，点击Upload上传软件包。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/vJmYHCwcSiWEBCOiH9CmfA/zh-cn_image_0000002839179143.png)
 



- []()[]()上传软件包成功后，点击AppGallery Connect可进入AGC查看软件包上传记录和检测结果，具体请参考[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368)。点击OK，关闭上传页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/eaZpG2ERSCa8_t7JDXL-Qg/zh-cn_image_0000002810979240.png)
 



 
 
[]()[]()
#### [h2]26.0.0以下版本

DevEco Studio 5.0.5.200版本开始，支持在DevEco Studio内上传应用软件包。上传软件包前，请先[创建应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
 
约束与限制
 

- 该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

- 该功能将会把您的应用包传至AppGallery Connect用于测试或上架。为了您的信息安全，请勿上传带有个人敏感信息的数据（如密码、源代码、私钥、调试安装包、业务日志等信息）。

- 仅Build Mode为Release的应用支持上传软件包，且确保软件包已配置Release签名。

 
操作步骤
 

- 在DevEco Studio菜单栏，点击Build > Upload Product。若未登录，请点击Sign in登录华为开发者账号。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/7LKWiBrYSz-ptsn6lh7G_g/zh-cn_image_0000002811139236.png)
 



- 登录成功后，返回DevEco Studio进入软件包上传界面。确认当前工程的product信息，选择需要上传的软件包类型，点击OK开始上传。



- 若当前上传的软件包仅做测试发布，请选择Generate app package and upload it to AppGallery Connect for test。

- 若软件包需要在全网正式发布，请选择Generate app package and upload it to AppGallery Connect for test and publish。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/ByzIbSiiS9WXOgQBQ87k0A/note_3.0-zh-cn.png) 


- 如需上传符号表信息，请勾选Upload your app's symbols选项。

- 上传的product可以通过点击DevEco Studio编辑区域右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/q9AhW_OoT9OHG65YXniAfA/zh-cn_image_0000002839099141.png)图标进行查看及切换。

- 可通过app.json5中bundleName/versionName字段修改当前product对应的包名/版本号信息。必须使用当前开发者账号下已在AppGallery注册且真实存在的包名。

- Build Version值由AGC计算后回传填入。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/L2eqc43SQ6eegc-W_4MDaQ/zh-cn_image_0000002839179145.png)
 



- 上传完成后，出现云测试的结果，点击View Full result in AppGallery Connect可进入AGC查看软件包上传记录和检测结果，具体请参考[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368)。点击Close关闭上传页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/dxcRfEOgQSutwjZlzkuhjA/zh-cn_image_0000002810979242.png)
 



 
 
[]()[]()
#### 发布.app文件到应用市场

将HarmonyOS应用/元服务打包成.app文件后上架到应用市场，发布详细操作指导请参考[发布HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-0000002271695230)或[发布元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-0000002327731065)。
 
 
[]()[]()
#### 附录

 
[]()[]()
#### [h2]CertificateTool下载
 


 | 
平台
   | 
包名
   | 
版本号
   | 
SHA256校验码
   | 
更新时间
  
  
 | 
Windows(64-bit)
   | 
[certificate-tool-windows-x64-1.0.0.1.zip](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/92/v3/aqVWHUspRTO9BJKZ-5NULQ/certificate-tool-windows-x64-1.0.0.1.zip)
   | 
1.0.0.1
   | 
dee6c2ae3b300fd7450bbeb2aadd96f1099ee5235ae627afcfad9b3ed3ded7da
   | 
2026/04/20
  
 
 | 
Mac(64-bit)
   | 
[certificate-tool-mac-x64-1.0.0.1.zip](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/bc/v3/l9egptIHRIyxS4tM_SPzuQ/certificate-tool-mac-x64-1.0.0.1.zip)
   | 
1.0.0.1
   | 
8afc53e6714cb7e8840114065012b5f706c265c056491c240e5433be311bf084
   | 
2026/04/20
  
 
 | 
Mac(ARM64)
   | 
[certificate-tool-mac-arm64-1.0.0.1.zip](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/90/v3/TeaUV0NbSvSx15zqhZRY0Q/certificate-tool-mac-arm64-1.0.0.1.zip)
   | 
1.0.0.1
   | 
07283684624b11c2db0c2ce2654729b5114b3085df68736a43967eda247a7b4e
   | 
2026/04/20
