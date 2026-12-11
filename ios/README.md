# 목표 상기 — iPhone 앱 포장 (Capacitor)

> 이 폴더(`ios/`)는 저장소 `joenami-dev/mokpyo` 안에 있어요. 앱 본체(`ios/www/index.html`)는 직접 고치지 말고 저장소 루트에서 `python3 src/build_pwa.py --ios`로 만들어요.

## 필요한 것
- **Mac** (Xcode는 Mac에서만 돌아가요) + Xcode (App Store에서 무료)
- Node.js 18+ (https://nodejs.org)
- Apple ID (무료). 내 아이폰에 직접 설치할 때는 개발자 등록(연 $99) 없이도 돼요. 단, 7일마다 다시 설치해야 해요.
- App Store/TestFlight 배포는 Apple Developer Program($99/년) 필요

## 설치 순서 (터미널에서)
```
cd ios
npm install
npx cap add ios
npx cap sync ios
npx cap open ios
```
(CocoaPods 오류가 나면 `brew install cocoapods` 후 다시 `npx cap sync ios`)

## Xcode에서
1. 왼쪽 파일 트리 맨 위 **App** → **Signing & Capabilities** → Team에서 내 Apple ID 선택
2. Bundle Identifier가 겹치면 `app.mokpyo.sanggi` 뒤에 아무 글자나 붙이기
3. 아이폰을 케이블로 연결 → 상단 기기 선택에서 내 아이폰 → ▶ 실행
4. 아이폰: 설정 → 개인정보 보호 및 보안 → **개발자 모드** 켜기 → 설정 → 일반 → VPN 및 기기 관리에서 내 Apple ID 신뢰

## 앱을 고친 뒤
`www/index.html` 을 교체하고 `npx cap sync ios` → Xcode에서 ▶.

## 이번 버전에 들어간 것 / 없는 것
- 들어감: 앱을 닫아도 울리는 **로컬 알림**(앞으로 48시간 중 최대 60개 예약, 앱을 열 때마다 갱신), 알림 버튼(했어요 / 1시간 뒤)
- 없음: **홈·잠금화면 위젯** (iOS는 Swift로 별도 위젯 확장을 만들어야 해요. 다음 단계)
- 알림 권한: 앱 설정 탭의 권한 버튼을 눌러 허용해야 알림이 예약돼요.
