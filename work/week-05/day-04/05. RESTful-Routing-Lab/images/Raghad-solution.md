### Raghad Solution - RESTful Routing from ERD


<h2>Students</h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>GET</td><td>/students</td><td>index</td><td>List all students</td></tr>
    <tr><td>POST</td><td>/students</td><td>create</td><td>Create a new student </td></tr>
    <tr><td>GET</td><td>/students/:id</td><td>show</td><td>Show details of a students</td></tr>
    <tr><td>PUT/PATCH</td><td>/students/:id</td><td>update</td><td>Update a student</td></tr>
    <tr><td>DELETE</td><td>/students/:id</td><td>destroy</td><td>Delete a student</td></tr>
</table>

<h2>Adressess</h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>GET</td><td>/adressess</td><td>index</td><td>Show student address</td></tr>
    <tr><td>POST</td><td>/adressess</td><td>create</td><td>Create a new address for student</td></tr>
    <tr><td>PUT/PATCH</td><td>/adressess/:id</td><td>update</td><td>Update a student address</td></tr>
    <tr><td>DELETE</td><td>/adressess/:id</td><td>destroy</td><td>Delete a student address</td></tr>
</table>

<h2>Courses</h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>GET</td><td>/courses</td><td>index</td><td>List all courses</td></tr>
    <tr><td>POST</td><td>/courses</td><td>create</td><td>Create a new course</td></tr>
    <tr><td>GET</td><td>/courses/:id</td><td>show</td><td>Show details of a course</td></tr>
    <tr><td>PUT/PATCH</td><td>/courses/:id</td><td>update</td><td>Update a course</td></tr>
    <tr><td>DELETE</td><td>/courses/:id</td><td>destroy</td><td>Delete a course</td></tr>
</table>

</table>

<h2>Instructors</h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>GET</td><td>/instructors</td><td>index</td><td>List all instructor</td></tr>
    <tr><td>POST</td><td>/instructors</td><td>create</td><td>Create a new instructor</td></tr>
    <tr><td>GET</td><td>/instructors/:id</td><td>show</td><td>Show details about instructor.</td></tr>
    <tr><td>PUT/PATCH</td><td>/instructors/:id</td><td>update</td><td>Update instructor</td></tr>
    <tr><td>DELETE</td><td>/instructors/:id</td><td>destroy</td><td>Delete instructor</td></tr>
</table>

<h2>Associate a student to course </h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>POST</td><td>/students/:student_id/courses/:course_id</td><td>create</td><td>Create a new course to student</td></tr>
    <tr><td>DELETE</td><td>/students/:student_id/courses/:course_id</td><td>destroy</td><td>Remove student from a course</td></tr>
</table>

<h2>Assign instructor to a Course </h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>POST</td><td>/courses/:course_id/instructors/:instructor_id</td><td>create</td><td>assign instuctor to a course</td></tr>
    <tr><td>DELETE</td><td>/courses/:course_id/instructors/:instructor_id</td>
    <td>destroy</td><td>remove instructor from a course</td></tr>
</table>

<h2>Assign address to a Student </h2>
<table border="1">
    <tr><th>HTTP Verb</th><th>Path</th><th>Action</th><th>Description</th></tr>
    <tr><td>POST</td><td>/students/:student_id/addressess/:address_id</td>
    <td>create</td><td>assign address to a student</td></tr><tr>
    <td>DELETE</td><td>/students/:student_id/addressess/:address_id</td>
    <td>destroy</td><td>remove address from a student</td></tr>
</table>
