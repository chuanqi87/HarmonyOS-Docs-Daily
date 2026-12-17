[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-no-cycle)

[]()[]()  
# @security/no-cycle
 

该规则禁止使用循环依赖。
 
[]()[]()
#### 规则配置

```screen
// code-linter.json5
{
  "rules": {
    "@security/no-cycle": "error"
  }
}
```
 
 
[]()[]()
#### 选项

该规则无需配置额外选项。
 
 
[]()[]()
#### 正例

```ts
// foo.ets
import {} from './bar';

// bar.ets
import {} from './index';
```
 
 
[]()[]()
#### 反例

```ts
// foo.ets
import {} from './bar';

// bar.ets
import {} from './foo';
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/pnPn9Fc_Rc6oZ_aq8YTxYw/note_3.0-zh-cn.png) 

反例中foo.ets文件依赖了bar.ets文件，bar.ets文件同时依赖了foo.ets文件，造成了循环依赖。
 

 
 
[]()[]()
#### 规则集

```screen
plugin:@security/all
```
 
Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
