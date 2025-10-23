@echo off
cd /d C:\Users\RUSTAM\mini_dokon

echo === Git avto push jarayoni boshlandi ===

REM Git repozitoriyani tayyorlash
git init

REM Barcha fayllarni qo'shamiz
git add .

REM Commit yaratamiz
git commit -m "Auto update"

REM Asosiy branchni main deb o'zgartiramiz
git branch -M main

REM Ulanishni tekshiramiz
git remote -v
if errorlevel 1 (
    git remote add origin https://github.com/atabekovrustambek9000-dotcom/mini-dokon.git
)

REM GitHub’ga push qilamiz
git push -u origin main

echo === GitHub’ga muvaffaqiyatli yuklandi! ===
pause
