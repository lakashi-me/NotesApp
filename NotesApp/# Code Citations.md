# Code Citations

## License: unknown
https://github.com/mdalamin706688/Task_Managment_App/blob/ba70e85163fa6a445df364842442e7b6557cbf64/tasks/templates/tasks/edit_task.html

```
<form method="post">
    {% csrf_token %}
    <div class="mb-3">
        <label for="{{ form.title.id_for_label }}" class="form-label">Title</label>
        {{ form.title }}
        {% if form.title.errors %}
            <div class="text-danger">{{ form.title.errors }}</div>
        {% endif %}
    </div>
    <div class="mb-3">
        <label
```


## License: unknown
https://github.com/RichBurman/highlands_project5/blob/9553d3aa09e48363179e07824f6d24c6966648bc/reviews/templates/reviews/add_review.html

```
<form method="post">
    {% csrf_token %}
    <div class="mb-3">
        <label for="{{ form.title.id_for_label }}" class="form-label">Title</label>
        {{ form.title }}
        {% if form.title.errors %}
            <div class="text-danger">{{ form.title.errors }}</div>
        {% endif %}
    </div>
    <div class="mb-3">
        <label
```

