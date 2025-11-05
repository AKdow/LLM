#git add 文件名/文件夹名
#git commit -m "首次提交（双引号内为提示信息）"
#git push -u git@github.com:AKdow/HCM.git main(分支名)
#-u为首次提交添加，将本地与远程分支关联，后序简化为git push（无需重复写oringin main）
#git pull  从远程仓库拉取
#由于GitHub不支持交互式 shell 访问（仅允许 Git 操作，如 push/pull 等）
#abc
# 删除远程 main 分支
#git push origin --delete main
# 若本地也有 main 分支，可同时删除本地
#git branch -D main

#git branch 查看本地分支
#git branch -r 查看远程分支
#git config --global push.default simple

#git branch --unset-upstream 本地分支           取消关联本地分支

#如果要指定其他本地分支（比如 dev）关联到 origin/main，则显式指定分支名：
#git branch --set-upstream-to=origin/main dev

#git branch -d 分支名        删除本地分支

# 若已有其他分支（如 test），直接切换
#git checkout test

#创建新分支
#git checkout -b temp

# 先拉取远程最新分支信息（确保能识别 origin/main）
#git fetch origin
#示例：基于远程 main 分支创建本地 main 分支并关联
#git checkout -b main origin/main
