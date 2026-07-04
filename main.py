<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>이도헌의 프로필</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            background-color: #0f172a; /* 시크한 다크 네이비 배경 */
            color: #f1f5f9;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }

        .profile-card {
            background: #1e293b; /* 카드 배경 */
            max-width: 450px;
            width: 90%;
            border-radius: 20px;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
            padding: 40px 30px;
            text-align: center;
            border: 1px solid #334155;
            transition: transform 0.3s ease;
        }

        .profile-card:hover {
            transform: translateY(-5px);
        }

        /* 기본 아바타 아이콘 스타일 */
        .profile-icon {
            font-size: 60px;
            background: #3b82f6;
            width: 100px;
            height: 100px;
            line-height: 100px;
            border-radius: 50%;
            margin: 0 auto 20px auto;
            box-shadow: 0 0 15px rgba(59, 130, 246, 0.5);
        }

        h1 {
            font-size: 26px;
            margin: 10px 0 5px 0;
            color: #ffffff;
            letter-spacing: 1px;
        }

        .subtitle {
            font-size: 16px;
            color: #3b82f6; /* 포인트 컬러 */
            margin-bottom: 25px;
            font-weight: bold;
            text-transform: uppercase;
        }

        /* 선호 리스트 스타일 */
        .info-section {
            background: #0f172a;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
            text-align: left;
        }

        .info-item {
            margin-bottom: 12px;
            font-size: 15px;
        }

        .info-item:last-child {
            margin-bottom: 0;
        }

        .label {
            font-weight: bold;
            color: #94a3b8;
            display: inline-block;
            width: 100px;
        }

        .value {
            color: #f1f5f9;
        }

        /* 버튼 스타일 */
        .github-btn {
            display: block;
            padding: 14px;
            background-color: #3b82f6;
            color: #ffffff;
            text-decoration: none;
            border-radius: 8px;
            font-weight: bold;
            font-size: 15px;
            transition: background 0.2s;
            box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.2);
        }

        .github-btn:hover {
            background-color: #2563eb;
        }
    </style>
</head>
<body>

    <div class="profile-card">
        <!-- 프로필 아이콘 (사진 대신 조이스틱 이모지) -->
        <div class="profile-icon">🕹️</div>
        
        <!-- 이름 및 직업 -->
        <h1>이도헌</h1>
        <div class="subtitle">Student</div>
        
        <!-- 프로필 상세 정보 -->
        <div class="info-section">
            <div class="info-item">
                <span class="label">👍 좋아하는 것</span>
                <span class="value">게임하기, 재미있게 놀기</span>
            </div>
            <div class="info-item">
                <span class="label">👎 싫어하는 것</span>
                <span class="value">딱히 없음! (무던한 편)</span>
            </div>
            <div class="info-item">
                <span class="label">💬 한마디</span>
                <span class="value">도헌의 깃허브에 오신 것을 환영합니다.</span>
            </div>
        </div>
        
        <!-- 깃허브 링크 (내 깃허브 주소로 변경하세요) -->
        <a href="https://github.com/your-username" target="_blank" class="github-btn">GitHub 팔로우하기</a>
    </div>

</body>
</html>
