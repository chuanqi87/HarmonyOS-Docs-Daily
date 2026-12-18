[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/theme-skinning)

[]()[]()   
# 设置应用内主题换肤
   
    
     []()[]()     
#### 概述
     
对于采用ArkTS开发的应用，提供了应用内组件的主题换肤功能，支持局部的深浅色切换及动态换肤。目前，该功能只支持设置应用内主题换肤，暂不支持在UIAbility或窗口层面进行主题设置，同时也不支持C-API和Node-API。
    
    
     []()[]()     
#### 自定义主题色
     
当应用需要使用换肤功能时，应自定义主题颜色。[CustomTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#customtheme)用于自定义主题色的内容，其属性可选，仅需对需要修改的token字段赋值，其余token将继承系统默认颜色值，可参考[系统默认的token颜色值](#系统缺省token色值)。请参照以下示例自定义主题色：
     
```TypeScript
import { CustomColors, CustomTheme } from '@kit.ArkUI';

export class AppColors implements CustomColors {
  // 自定义主题色
  public brand: ResourceColor = '#FF75D9';
  // 使用$r，让一级警示色在深色和浅色模式下，设置为不同的颜色
  public warning: ResourceColor = $r('sys.color.ohos_id_color_warning');
}

export class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

export let gAppTheme: CustomTheme = new AppTheme();
```
    
    
     []()[]()     
#### 设置应用内组件自定义主题色
     
      
-        
若在页面入口处设置应用内组件自定义主题色，需确保在页面build前执行[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)。
       
示例代码中，[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件获取当前生效的Theme对象。
       
```TypeScript
// Index.ets
import { Theme, ThemeControl } from '@kit.ArkUI';
import { gAppTheme } from './AppTheme';

// 在页面build前执行ThemeControl
ThemeControl.setDefaultTheme(gAppTheme);

@Entry
@Component
struct DisplayPage {
  @State menuItemColor: ResourceColor = $r('sys.color.background_primary');

  onWillApplyTheme(theme: Theme) {
    this.menuItemColor = theme.colors.backgroundPrimary;
  }

  build() {
    Column() {
      List({ space: 10 }) {
        ListItem() {
          Column({ space: '5vp' }) {
            Text('Color mode')
              .margin({ top: '5vp', left: '14fp' })
              .width('100%')
            Row() {
              Column() {
                Text('Light')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .alignSelf(ItemAlign.Center)
                Radio({ group: 'light or dark', value: 'light' })
                  .checked(true)
              }
              .width('50%')

              Column() {
                Text('Dark')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .alignSelf(ItemAlign.Center)
                Radio({ group: 'light or dark', value: 'dark' })
              }
              .width('50%')
            }
          }
          .width('100%')
          .height('90vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }

        ListItem() {
          Column() {
            Text('Brightness')
              .width('100%')
              .margin({ top: '5vp', left: '14fp' })
            Slider({ value: 40, max: 100 })
          }
          .width('100%')
          .height('70vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }

        ListItem() {
          Column() {
            Row() {
              Column({ space: '5vp' }) {
                Text('Touch sensitivity')
                  .fontSize('16fp')
                  .textAlign(TextAlign.Start)
                  .width('100%')
                Text('Increase the touch sensitivity of your screen' +
                  ' for use with screen protectors')
                  .fontSize('12fp')
                  .fontColor(Color.Blue)
                  .textAlign(TextAlign.Start)
                  .width('100%')
              }
              .alignSelf(ItemAlign.Center)
              .margin({ left: '14fp' })
              .width('75%')

              Toggle({ type: ToggleType.Switch, isOn: true })
                .margin({ right: '14fp' })
                .alignSelf(ItemAlign.Center)
            }
            .width('100%')
            .height('80vp')
          }
          .width('100%')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }
        ListItem() {
          Column() {
            Text('Warning')
              .width('100%')
              .margin({ top: '5vp', left: '14fp' })
            Button('Text')
              .type(ButtonType.Capsule)
              .role(ButtonRole.ERROR)
              .width('40%')
          }
          .width('100%')
          .height('70vp')
          .borderRadius('10vp')
          .backgroundColor(this.menuItemColor)
        }
      }
    }
    .padding('10vp')
    .backgroundColor('#dcdcdc')
    .width('100%')
    .height('100%')
  }
}
```
      
      
-        
若在UIAbility中设置应用内组件自定义主题色，需在onWindowStageCreate()方法的windowStage.[loadContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9)的完成时回调中调用[ThemeControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#themecontrol).[setDefaultTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#setdefaulttheme)，设置应用内组件的自定义主题色。
       
```TypeScript
// EntryAbility.ets
import {AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window, CustomColors, ThemeControl } from '@kit.ArkUI';

class AppColors implements CustomColors {
  fontPrimary = 0xFFD53032;
  iconOnPrimary = 0xFFD53032;
  iconFourth = 0xFFD53032;
}

const abilityThemeColors = new AppColors();

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
  }

  onDestroy() {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
  }

  onWindowStageCreate(windowStage: window.WindowStage) {
    // Main window is created, set main page for this ability
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');

    windowStage.loadContent('pages/Index', (err, data) => {
      if (err.code) {
        hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
        return;
      }
      hilog.info(0x0000, 'testTag', 'Succeeded in loading the content. Data: %{public}s', JSON.stringify(data) ?? '');
      // 在onWindowStageCreate()方法中setDefaultTheme
      ThemeControl.setDefaultTheme({ colors: abilityThemeColors });
      hilog.info(0x0000, 'testTag', '%{public}s', 'ThemeControl.setDefaultTheme done');
    });
  }
}
```
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/9WUs8KMRSya_AOA_lXvBNg/zh-cn_image_0000002838523701.png)
       
        ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Bn13J1N_RIq39QfkRDSx9g/note_3.0-zh-cn.png)         
         
          
-            
当setDefaultTheme的参数为undefined时，会清除先前设置的自定义主题，默认token值对应的色值参考[系统缺省token色值](#系统缺省token色值)。
          
          
-            
setDefaultTheme需要在ArkUI初始化后即windowStage.loadContent的完成时回调中使用。
          
         
        
       
      
     
    
    
     []()[]()     
#### 设置应用局部页面自定义主题风格
     
通过设置[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，将自定义主题Theme的配色应用于内部组件的默认样式。在WithTheme的作用范围内，组件的配色会根据Theme的配色进行调整。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/ULrwgZe4TVCB97GkAy9eIg/note_3.0-zh-cn.png)       
       
在自定义节点[BuilderNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode)中使用[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)，为了确保显示效果正确，需手动传递系统环境变化事件，触发节点的全量更新，详细请参考BuilderNode系统环境变化更新[updateConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12)。
      
     
     
如示例所示，使用WithTheme({ theme: this.customTheme })可将作用域内组件的配色设置为自定义主题风格。后续可以通过更新this.customTheme来更换主题风格。[onWillApplyTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12)回调函数用于使自定义组件能够获取当前生效的Theme对象。
     
```TypeScript
import { CustomColors, CustomTheme, Theme } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
// 请将$r('app.color.xxx')替换为实际资源文件
class AppColors implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand_purple');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand_purple');
}

class AppColorsSec implements CustomColors {
  public fontPrimary: ResourceColor = $r('app.color.brand');
  public backgroundEmphasize: ResourceColor = $r('app.color.brand');
}

class AppTheme implements CustomTheme {
  public colors: AppColors = new AppColors();
}

class AppThemeSec implements CustomTheme {
  public colors: AppColors = new AppColorsSec();
}

@Entry
@Component
struct DisplayPage1 {
  @State customTheme: CustomTheme = new AppTheme();
  // 请将$r('app.string.SetCustomThemeStyle')替换为实际资源文件，在本示例中该资源文件的value值为"设置应用局部页面自定义主题风格"
  @State message: ResourceStr = $r('app.string.SetCustomThemeStyle');
  count = 0;

  build() {
    WithTheme({ theme: this.customTheme }) {
      Row(){
        Column() {
          Text('WithTheme')
            .fontSize(30)
            .margin({bottom: 10})
          Text(this.message)
            .margin({bottom: 10})
          Button('change theme').onClick(() => {
            this.count++;
            if (this.count > 1) {
              this.count = 0;
            }
            switch (this.count) {
              case 0:
                this.customTheme = new AppTheme();
                break;
              case 1:
                this.customTheme = new AppThemeSec();
                break;
              default:
                break;
            }
          })
        }
        .width('100%')
      }
      .height('100%')
      .width('100%')
    }
  }
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/hVLsw7VwSmSXLQGtyUxHOQ/zh-cn_image_0000002810523800.gif)
    
    
     []()[]()     
#### 设置应用页面局部深浅色
     
通过[WithTheme](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-with-theme)可以设置三种颜色模式，跟随系统模式，浅色模式和深色模式。
     
在WithTheme的作用范围内，组件的样式资源值会根据指定的模式，读取对应的深浅色模式系统和应用资源值。这意味着，在WithTheme作用范围内，组件的配色会根据所指定的深浅模式进行调整。
     
如下面的示例所示，通过WithTheme({ colorMode: ThemeColorMode.DARK })，可以将作用范围内的组件设置为深色模式。
     
设置局部深浅色时，需要添加dark.json资源文件，深浅色模式才会生效。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/9kQ-oBAFRkC6ruC3a2W9BQ/zh-cn_image_0000002838483733.png)
     
dark.json数据示例：
     
```ts
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#000000"
      }
    ]
  }
```
     
```TypeScript
import { ThemeControl } from '@kit.ArkUI';

ThemeControl.setDefaultTheme(undefined);

@Entry
@Component
struct DisplayPage3 {
  @State message: string = 'Hello World';
  @State colorMode: ThemeColorMode = ThemeColorMode.DARK;

  build() {
    WithTheme({ colorMode: this.colorMode }) {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button('Switch ColorMode').onClick(() => {
            if (this.colorMode === ThemeColorMode.LIGHT) {
              this.colorMode = ThemeColorMode.DARK;
            } else if (this.colorMode === ThemeColorMode.DARK) {
              this.colorMode = ThemeColorMode.LIGHT;
            }
          })
        }
        .width('100%')
      }
      .backgroundColor($r('sys.color.background_primary'))
      .height('100%')
      // 扩展安全区，实现沉浸式深浅色变更效果
      .expandSafeArea(
        [SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.END, SafeAreaEdge.BOTTOM, SafeAreaEdge.START])
    }
  }
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/KoRlURoZRY6FSNCoVrLspQ/zh-cn_image_0000002810363806.png)
    
    
     []()[]()     
#### 系统缺省token色值
     
      
               
          | Token          | 场景类别          | Light          | 说明          | Dark          | 说明        
                      
          | theme.colors.brand          | 品牌色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/Hoh6T8tgRDOqHCJFkCaVWg/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Kbu5x4umSKukYu7dvcrKFw/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.warning          | 一级警示色          | #ffe84026          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/u6NcWvOQSD-P06No7x7dgQ/zh-cn_image_0000002838483735.png)          | #ffd94838          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Hn07UcP5SXGz4C17UoDUYA/zh-cn_image_0000002810363808.png)        
        
          | theme.colors.alert          | 二级警示色          | #ffed6f21          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KGqGJji8SDelw1OEFWI5kA/zh-cn_image_0000002838523705.png)          | #ffdb6b42          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/yi-9vTCHTkyVlZOUc1UcXA/zh-cn_image_0000002810523804.png)        
        
          | theme.colors.confirm          | 确认色          | #ff64bb5c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/4-Dn-dx_SfW45WbCnRZxNA/zh-cn_image_0000002838483737.png)          | #ff5be854          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/j3977jYdTzug4c2OKurcNw/zh-cn_image_0000002810363810.png)        
        
          | theme.colors.fontPrimary          | 一级文本          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/NeCxkGDjRCavf53XDzYFPg/zh-cn_image_0000002838523707.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/uvyF3L8YR1SE6X54sseKBg/zh-cn_image_0000002810523806.png)        
        
          | theme.colors.fontSecondary          | 二级文本          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/0iRxyH1mTMWsOFs-OvHEsw/zh-cn_image_0000002838483739.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/4c0E2YHiS2qmyR6a4ZJPuA/zh-cn_image_0000002810363812.png)        
        
          | theme.colors.fontTertiary          | 三级文本          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/OHwN-1q7TUiFPOBqFSiFVw/zh-cn_image_0000002838523709.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/5O0AC9FnSXG8-V9Uf1dIRQ/zh-cn_image_0000002810523808.png)        
        
          | theme.colors.fontFourth          | 四级文本          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/gydRhnJxRcmTEruEhZnmig/zh-cn_image_0000002838483741.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/m6c-t6jGSVWnD5ozVPsNyg/zh-cn_image_0000002810363814.png)        
        
          | theme.colors.fontEmphasize          | 高亮文本          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/vCyyCZVuQBmMVTo9Ecc4oQ/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/iRVUMQ4mQwC7V0XOMROLCA/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.fontOnPrimary          | 一级文本反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/4CxEMy7MTQ2inCH6t1SG0A/zh-cn_image_0000002838523711.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/e3AQ0jojT8qP-1yCTi_chw/zh-cn_image_0000002810523810.png)        
        
          | theme.colors.fontOnSecondary          | 二级文本反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/wQ2uDtqjSr2CiMe3xf_Esw/zh-cn_image_0000002810363812.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/okw8DTcQQP6duIc2m0y5og/zh-cn_image_0000002838483739.png)        
        
          | theme.colors.fontOnTertiary          | 三级文本反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/fFVaoCadTiWFkeJ89TN5Ng/zh-cn_image_0000002810523808.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/3fkCD8MsRRWhSZbn5-5ZvQ/zh-cn_image_0000002838523709.png)        
        
          | theme.colors.fontOnFourth          | 四级文本反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Uzfdk0rfSKqGrqI-NsnrRA/zh-cn_image_0000002810363814.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/IvWhxaU7SoWMj3pkUvch7g/zh-cn_image_0000002838483741.png)        
        
          | theme.colors.iconPrimary          | 一级图标          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/hjmopHGJQDWRhnXovmvRiQ/zh-cn_image_0000002838523707.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/jnb3atxuQTCv_NdsqO7HJQ/zh-cn_image_0000002810523806.png)        
        
          | theme.colors.iconSecondary          | 二级图标          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/CcEN7_5LQkGb7y6mhGZmrQ/zh-cn_image_0000002838483739.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/aQAQq1xlQWGVrjSa3f_BeQ/zh-cn_image_0000002810363812.png)        
        
          | theme.colors.iconTertiary          | 三级图标          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Z1bwGYvaTLGDjCVfnEiduw/zh-cn_image_0000002838523709.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/fK_aC2ZOTN2wpoXMmLNGnw/zh-cn_image_0000002810523808.png)        
        
          | theme.colors.iconFourth          | 四级图标          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/YSq3vNC0QQuDG1B6JsexAA/zh-cn_image_0000002838483741.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/dvlCNk12Rha0Z3u0nrrCpg/zh-cn_image_0000002810363814.png)        
        
          | theme.colors.iconEmphasize          | 高亮图标          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/0tcY7c57TteQ9L4RBmXv3w/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/pH_BtzLmSgS_X6SF1M8z2w/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.iconSubEmphasize          | 高亮辅助图标          | #660a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/hbmu5Em2SJS5xO7dqg411Q/zh-cn_image_0000002838483743.png)          | #66317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/Bs23cWsPTkeEdDKdbv2Vrg/zh-cn_image_0000002810363816.png)        
        
          | theme.colors.iconOnPrimary          | 一级图标反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/LoUdGoi2S8anRoWJCDZvVw/zh-cn_image_0000002838523711.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/4vckqAgMQCCaUaMNzfzHRA/zh-cn_image_0000002810523810.png)        
        
          | theme.colors.iconOnSecondary          | 二级图标反色          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/jL4FsnVzTMe_wseir-fyig/zh-cn_image_0000002810363812.png)          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/HRAWrFvhRF2R9FN3bFSxdg/zh-cn_image_0000002838483739.png)        
        
          | theme.colors.iconOnTertiary          | 三级图标反色          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/lD5Z-yv4SkO4lbnVl1t-3A/zh-cn_image_0000002810523808.png)          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/pLnf9MB6T2ezstOMagVWjQ/zh-cn_image_0000002838523709.png)        
        
          | theme.colors.iconOnFourth          | 四级图标反色          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/k-rUQ5F5R_C95ngnGKambA/zh-cn_image_0000002810363814.png)          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/_SJ50dmxTs2eQkgc7ieX4g/zh-cn_image_0000002838483741.png)        
        
          | theme.colors.backgroundPrimary          | 一级背景（实色/不透明色）          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/u5uJzIukR1W1X-qTwQVVoQ/zh-cn_image_0000002838523711.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/YBQA5jhxQ6yPZ2gzy1dBqA/zh-cn_image_0000002838523713.png)        
        
          | theme.colors.backgroundSecondary          | 二级背景（实色/不透明色）          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/ubcD9EtpTL6l9lhV2iFfHw/zh-cn_image_0000002810523812.png)          | #ff191a1c          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/oAHq8RKjQvauGx_aJbUztA/zh-cn_image_0000002838483745.png)        
        
          | theme.colors.backgroundTertiary          | 三级背景（实色/不透明色）          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/V6pFIb-oRmSHscmi_FewLg/zh-cn_image_0000002810363818.png)          | #ff202224          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/7GAF8jokTqCxxvKQiThCXg/zh-cn_image_0000002838523715.png)        
        
          | theme.colors.backgroundFourth          | 四级背景（实色/不透明色）          | #ffd1d1d6          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/9fHmz3tsSgOrdLKCYTvsKQ/zh-cn_image_0000002810523814.png)          | #ff2e3033          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/xAkryodZQZ2n5yozUwbiMg/zh-cn_image_0000002838483747.png)        
        
          | theme.colors.backgroundEmphasize          | 高亮背景（实色/不透明色）          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/SXeTnn8TRfWDWk7ehuTdKw/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/XP8EINsQQ0S4UmmAcSR0iw/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.compForegroundPrimary          | 前背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Ssr35yZXTQGNy_7D6YIl4A/zh-cn_image_0000002810523810.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/2RnFACZ5Q8WROcdj2hfqng/zh-cn_image_0000002838523713.png)        
        
          | theme.colors.compBackgroundPrimary          | 白色背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/LyhorslMQimhAYgdnQkrtg/zh-cn_image_0000002838523711.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/4RA7C1l8SE62u9IahTyWag/zh-cn_image_0000002838523711.png)        
        
          | theme.colors.compBackgroundPrimaryTran          | 白色透明背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/8SbjoJ4kSOWN1GyCINsoGA/zh-cn_image_0000002838523711.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/grJpgFhjQVeEfdYZhKBNPw/zh-cn_image_0000002810363814.png)        
        
          | theme.colors.compBackgroundPrimaryContrary          | 常亮背景          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/Oa_Pxh-DSeeQDkSxHmfMIQ/zh-cn_image_0000002838523711.png)          | #ffe5e5e5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/TAj-gbf_Tsi0NJEdy9-44w/zh-cn_image_0000002838523713.png)        
        
          | theme.colors.compBackgroundGray          | 灰色背景          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/t7B-xfrGRjOcnmz4U1tppg/zh-cn_image_0000002810523812.png)          | #ffe5e5ea          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/iAG0sApuRoKDCClnQBdBmQ/zh-cn_image_0000002810363818.png)        
        
          | theme.colors.compBackgroundSecondary          | 二级背景          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/fvu6_BIeQyeGr_EXgdAjTQ/zh-cn_image_0000002810363820.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/HuxrJVO9QvaZCu2ZilhbvA/zh-cn_image_0000002838523717.png)        
        
          | theme.colors.compBackgroundTertiary          | 三级背景          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/72A1240KQxmVzwC5uu1jmQ/zh-cn_image_0000002810523816.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/FMN0RR8oQ-SxO6dgRYJJKQ/zh-cn_image_0000002838483749.png)        
        
          | theme.colors.compBackgroundEmphasize          | 高亮背景          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/iVPCZUM8RMKwTy2HOlwVqQ/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/FEtIvC6KQ3mIT7a9zrFtrw/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.compBackgroundNeutral          | 黑色中性高亮背景          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/adQr2Q1wS_yVWdTwXXBeDg/zh-cn_image_0000002810523810.png)          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/jfLTE18oQVSNlIwLL-EwSQ/zh-cn_image_0000002838523711.png)        
        
          | theme.colors.compEmphasizeSecondary          | 20%高亮背景          | #330a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/ajxYrdFhQgymDhntlXnx7w/zh-cn_image_0000002810363822.png)          | #33317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/Eq5tJQMuTWyGiGflnOneSA/zh-cn_image_0000002838523719.png)        
        
          | theme.colors.compEmphasizeTertiary          | 10%高亮背景          | #190a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/ErCZSMi1SAyU2nKCKw8IPg/zh-cn_image_0000002810523818.png)          | #19317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/JXPvMBacSiGtZ4E-hfQW7Q/zh-cn_image_0000002838483751.png)        
        
          | theme.colors.compDivider          | 分割线颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/-UrZ4aA6QQOb7sLV27El9A/zh-cn_image_0000002838483741.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/7vFlYwmORuuCqtYhn7JC8g/zh-cn_image_0000002810363814.png)        
        
          | theme.colors.compCommonContrary          | 通用反色          | #ffffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/ToOGV9pvSHel53PnyLDnVw/zh-cn_image_0000002838523711.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/SFPh6UfdQGy7eArIa1Y91Q/zh-cn_image_0000002810523810.png)        
        
          | theme.colors.compBackgroundFocus          | 获焦态背景色          | #fff1f3f5          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/xbZgGsaaRZSrt450tJVPsw/zh-cn_image_0000002810523812.png)          | #ff000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/3s-iurPNSiKO0UdVgLq8FQ/zh-cn_image_0000002810523810.png)        
        
          | theme.colors.compFocusedPrimary          | 获焦态一级反色          | #e5000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/jCfoMxZUQEyzmlY4zutLyg/zh-cn_image_0000002838523707.png)          | #e5ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/ERtPNQewRb2O9zNnR9SmNg/zh-cn_image_0000002810523806.png)        
        
          | theme.colors.compFocusedSecondary          | 获焦态二级反色          | #99000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/w1Eo48iHSnGbL5rZXjqP0Q/zh-cn_image_0000002838483739.png)          | #99ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Ayl8OO9ASvCujMCxa1fjng/zh-cn_image_0000002810363812.png)        
        
          | theme.colors.compFocusedTertiary          | 获焦态三级反色          | #66000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/XXKyM3tkSiOafJJwBjaBYw/zh-cn_image_0000002838523709.png)          | #66ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/gwY1iTSCT9um-uNaetSDTg/zh-cn_image_0000002810523808.png)        
        
          | theme.colors.interactiveHover          | 通用悬停交互式颜色          | #0c000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/rpbeFeO5Swa-i2H5GhfnCw/zh-cn_image_0000002810523816.png)          | #0cffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/wTH-Q_rBSPSlORrtKaVx_Q/zh-cn_image_0000002838483749.png)        
        
          | theme.colors.interactivePressed          | 通用按压交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/I5xfVUFxQWq8I-QHSn0L1w/zh-cn_image_0000002810363820.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/ck6q3vGYTuae1Y1vadKZgw/zh-cn_image_0000002838523717.png)        
        
          | theme.colors.interactiveFocus          | 通用获焦交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/rf-guoSuTd6beuu_CrSAeQ/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/czQ3Gx8RTw6HMaXh1Mu6mw/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.interactiveActive          | 通用激活交互式颜色          | #ff0a59f7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/M2Q9sZSNRCmhWPwppzqWHg/zh-cn_image_0000002838523703.png)          | #ff317af7          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Tln4_W3BRyKmbY4ZOO-VXw/zh-cn_image_0000002810523802.png)        
        
          | theme.colors.interactiveSelect          | 通用选择交互式颜色          | #33000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/jUQQFPbjRKagwnuFJNfPHA/zh-cn_image_0000002838483741.png)          | #33ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Hu6tYm02RcelJ5oz8_mFEQ/zh-cn_image_0000002810363814.png)        
        
          | theme.colors.interactiveClick          | 通用点击交互式颜色          | #19000000          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/hJRv1faCSTGk5DJ85V2sUw/zh-cn_image_0000002810363820.png)          | #19ffffff          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/KX5gNrGmTlaUGpyJGuXUGw/zh-cn_image_0000002838523717.png)        
             
     
     
各个token色值可影响的组件可参考[Colors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-theme#colors)接口说明。
