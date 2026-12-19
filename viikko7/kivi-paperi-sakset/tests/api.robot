*** Settings ***
Library    RequestsLibrary
Library    Collections


*** Variables ***
${BASE_URL}    http://127.0.0.1:8000
&{VALID_GAME}    mode=a
&{INVALID_GAME}    mode=x
&{UNKNOWN_MOVE}    sessionId=tuntematon    move=k


*** Test Cases ***
Kelvollinen Pelimuoto Luodaan
    ${session}=    POST    ${BASE_URL}/api/games    json=${VALID_GAME}    expected_status=200
    Status Should Be    200    ${session}
    Dictionary Should Contain Key    ${session.json()}    sessionId
    Should Be Equal    ${session.json()}[mode]    a

Virheellinen Pelimuoto Hylataan
    ${session}=    POST    ${BASE_URL}/api/games    json=${INVALID_GAME}    expected_status=400
    Status Should Be    400    ${session}
    Should Contain    ${session.json()}[error]    kelvollinen pelimuoto

Tuntematon Istunto Hylataan
    ${session}=    POST    ${BASE_URL}/api/move    json=${UNKNOWN_MOVE}    expected_status=400
    Status Should Be    400    ${session}
    Should Contain    ${session.json()}[error]    Peliä ei löytynyt

Peli Paattyy Kolmen Voiton Ja Kahden Johdolla
    ${game}=    POST    ${BASE_URL}/api/games    json=${VALID_GAME}
    ${session_id}=    Set Variable    ${game.json()}[sessionId]
    ${win_move}=    Create Dictionary    sessionId=${session_id}    move=k    opponentMove=s
    ${lose_move}=    Create Dictionary    sessionId=${session_id}    move=s    opponentMove=k

    FOR    ${round}    IN RANGE    2
        ${result}=    POST    ${BASE_URL}/api/move    json=${win_move}
        ${result}=    POST    ${BASE_URL}/api/move    json=${lose_move}
    END

    ${result}=    POST    ${BASE_URL}/api/move    json=${win_move}
    Should Be Equal As Integers    ${result.json()}[score][ekan_pisteet]    3
    Should Be Equal As Integers    ${result.json()}[score][tokan_pisteet]    2
    Should Not Be True    ${result.json()}[gameOver]

    ${result}=    POST    ${BASE_URL}/api/move    json=${win_move}
    Should Be Equal As Integers    ${result.json()}[score][ekan_pisteet]    4
    Should Be Equal As Integers    ${result.json()}[score][tokan_pisteet]    2
    Should Be True    ${result.json()}[gameOver]
    ${result}=    POST    ${BASE_URL}/api/move
    ...    json=${win_move}    expected_status=400
    Should Contain    ${result.json()}[error]    jo päättynyt
