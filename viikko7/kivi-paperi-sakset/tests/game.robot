*** Settings ***
Library    Browser

Suite Setup       Open Application
Suite Teardown    Close Browser


*** Variables ***
${BASE_URL}    http://127.0.0.1:8000


*** Test Cases ***
Etusivu Nayttaa Pelin Sisallon
    ${heading} =    Get Text    css=h1
    Should Contain    ${heading}    Anna kohtalon
    ${title} =    Get Text    css=#card-title
    Should Be Equal    ${title}    Valitse vastustajasi
    ${mode_count} =    Get Element Count    css=input[name="mode"]
    Should Be Equal As Integers    ${mode_count}    3
    ${move_count} =    Get Element Count    css=.move-button
    Should Be Equal As Integers    ${move_count}    3

Kiertaja Pelimuoto Voidaan Aloittaa
    Aloita Pelimuoto    b

    ${mode_name} =    Get Text    css=#mode-name
    Should Be Equal    ${mode_name}    Kiertäjä
    ${player_score} =    Get Text    css=#player-score
    Should Be Equal    ${player_score}    0
    ${opponent_score} =    Get Text    css=#opponent-score
    Should Be Equal    ${opponent_score}    0
    ${draw_score} =    Get Text    css=#draw-score
    Should Be Equal    ${draw_score}    0
    ${move_count} =    Get Element Count    css=.move-button
    Should Be Equal As Integers    ${move_count}    3

Kaksinpeli Laskee Kierroksen Voiton
    Aloita Pelimuoto    a

    Click    css=button[data-move=k]
    ${prompt} =    Get Text    css=#prompt
    Should Be Equal    ${prompt}    Pelaaja 2, valitse siirtosi
    Click    button[data-move=s]

    ${prompt} =    Get Text    css=#prompt
    Should Be Equal    ${prompt}    Kivi vastaan Sakset
    ${round_result} =    Get Text    css=#round-result
    Should Be Equal    ${round_result}    Pelaaja 1 voittaa kierroksen.
    ${player_score} =    Get Text    css=#player-score
    Should Be Equal    ${player_score}    1
    ${opponent_score} =    Get Text    css=#opponent-score
    Should Be Equal    ${opponent_score}    0

Kaksinpeli Vaatii Kolmen Voiton Ja Kahden Johdon
    Aloita Pelimuoto    a

    FOR    ${round}    IN RANGE    2
        Click    css=button[data-move=k]
        Click    css=button[data-move=s]
        Click    css=button[data-move=s]
        Click    css=button[data-move=k]
    END

    Click    css=button[data-move=k]
    Click    css=button[data-move=s]
    ${player_score} =    Get Text    css=#player-score
    Should Be Equal    ${player_score}    3
    ${opponent_score} =    Get Text    css=#opponent-score
    Should Be Equal    ${opponent_score}    2
    ${round_result} =    Get Text    css=#round-result
    Should Be Equal    ${round_result}    Pelaaja 1 voittaa kierroksen.
    Get Element States    css=button[data-move=k]    *=    enabled

    Click    css=button[data-move=k]
    Click    css=button[data-move=s]
    ${player_score} =    Get Text    css=#player-score
    Should Be Equal    ${player_score}    4
    ${opponent_score} =    Get Text    css=#opponent-score
    Should Be Equal    ${opponent_score}    2
    ${round_result} =    Get Text    css=#round-result
    Should Be Equal    ${round_result}    Pelaaja 1 voittaa pelin!
    Get Element States    css=button[data-move=k]    *=    disabled

Muistava Tekoaly Pelimuoto Voidaan Aloittaa
    Aloita Pelimuoto    c

    ${mode_name} =    Get Text    css=#mode-name
    Should Be Equal    ${mode_name}    Muistava kissa
    Click    css=button[data-move=k]
    ${prompt} =    Get Text    css=#prompt
    Should Contain    ${prompt}    vastaan

Pelin Lopetus Palaa Aloitusnakymaan
    Aloita Pelimuoto    b
    Click    css=#change-mode

    ${title} =    Get Text    css=#card-title
    Should Be Equal    ${title}    Valitse vastustajasi


*** Keywords ***
Open Application
    New Browser    firefox    headless=True
    New Context
    New Page    ${BASE_URL}/

Aloita Pelimuoto
    [Arguments]    ${mode}
    Go To    ${BASE_URL}/
    Check Checkbox    css=input[name="mode"][value="${mode}"]    force=True
    Click    css=#start-form button[type="submit"]
    Wait For Elements State    css=#game    visible
