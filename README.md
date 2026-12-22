# stepik_auto_tests_course_final_project

This is a project from Stepik UI Automatization course.
The project tests the website '*selenium1py.pythonanywhere.com*'.

Project uses Selenium v.4.30.0 and PyTest v.8.3.4 technologies.

## Website requires VPN for it to work!!!
<br>

### Requirements install:
    
    python -m pip install -r requirements.txt

### Launch all tests marked as 'need_review':

    pytest -v --tb=line --language=en -m need_review

### Available marks:

- login_guest
- user_add_to_basket
- need_review

To use marks add '-m' in your command

### Available browsers and languages:

You can choose between chrome and firefox browsers with '--browser_name' flag.
<br>You can choose any language with ISO 639-1 code by using parameter '--language'.

**Example**:

    pytest -v --tb=line --browser_name=firefox --language=en -m need_review

