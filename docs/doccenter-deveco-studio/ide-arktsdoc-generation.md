[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-generation)

[]()[]()  
# 文档生成
 

DevEco Studio支持通过Generate ArkTSDoc功能，将代码文件中变量、方法、接口、类等需要对外暴露的信息快速生成相应的参考文档。
 
从DevEco Studio 6.1.0 Beta1版本开始，ArkTSDoc功能支持多模块导出，以及导出时支持设置不需要被导出的目录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/cFqjIyOcSD6cJj4bL3anSg/note_3.0-zh-cn.png) 


- 当前支持对工程或目录下.ets/.ts/.js/.md格式文件生成ArkTSDoc文档。

- 文件中export的变量、方法、接口、类等将生成相应的ArkTSDoc文档，未export的对象不支持生成。

- 若选择对工程/目录整体导出ArkTSDoc文档，生成后的ArkTSDoc文档目录和原目录结构一致。

 

 
[]()[]()
#### 生成步骤

 

- 在菜单栏选择Tools > Generate ArkTSDoc...进入ArkTSDoc生成界面。

- 设置生成ArkTSDoc的范围，可选择整个工程、单个模块或多个模块，某个目录或单个文件进行导出。


点击Modules后的下拉箭头，会弹出所有模块，可以选择单个或多个模块作为导出范围。当模块数量较多时，可以使用检索功能，快速定位模块。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/OyTUNhtVTI-aQnPMpl-C3g/zh-cn_image_0000002792863756.png)
 



- 在导出时，可以在Command line arguments设置无需被导出的目录，使用"-e"子命令进行指定，多个目录使用英文";"分隔，使用"./"开头路径代表项目根路径。


从DevEco Studio 6.1.0 Release版本开始，Command line arguments填写时支持Ant风格的路径匹配模式。在Ant风格中，使用'?'匹配单字符、'*'匹配单层目录/文件、'**'匹配任意层目录等。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/IA5haA7BRaeSbnZLe1rVow/zh-cn_image_0000002821823667.png)
 



- 在Output directory中输入导出ArkTSDoc的存储路径后，点击Generate。

- 若勾选Open generated documentation in browser选项，在生成ArkTSDoc后，将自动打开相应页面查看生成的文档。配置完毕后点击Generate，开始扫描并生成ArkTSDoc文档。


生成的ArkTSDoc左侧文档目录和原工程目录结构一致，右侧可点击跳转到当前文件包含的某个变量、方法、接口或类的文档位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/2H49vHK9QHmu48pj_J4PCQ/zh-cn_image_0000002821743663.png)
 
若没有勾选Open generated documentation in browser选项，在生成ArkTSDoc后，DevEco Studio右下角弹出对应提示框，可以点击Go to Folder跳转到生成的ArkTSDoc文件夹，用浏览器打开文件夹中index.html文件即可查看ArkTSDoc文档。
 



 
[]()[]()
#### 生成效果示例

注释格式要求：当前仅支持“/** */”文档注释格式；支持param等[标准标签](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdocs-standard-label)和myTag等自定义标签生成相应文档。
```screen
/**
 * Prints "log" logs.
 *
 * @param { string } message - Text to print.
 * @myTag
 * @since 11
 */
```
 
 
 
代码示例：
 
```screen
/**
 * Defines the demo class
 *
 * @since 11
 */
export class Demo {
    /**
     * Prints "log" logs.
     *
     * @param { string } message - Text to print.
     * @myTag
     * @since 11
     */
    static log(message: string): void {
        
    }
}
```
 
ArkTSDoc文档生成结果：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/VJ6Mks88QGqvXKwtlJZPcQ/zh-cn_image_0000002793023718.png)
