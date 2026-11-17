{% extends "mail_templated/base.tpl" %}

{% block subject %}
Activation Email
{% endblock %}

{% block html %}
your token:
<a href="http://127.0.0.1:8000/accounts/api/v1/reset-password/{{token}}">{{token}}</a>
{% endblock %}