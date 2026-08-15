function withMessage(Component) {
  return function () {
    return (
      <>
        <h1>Welcome</h1>
        <Component />
      </>
    );
  };
}
// Create Enhanced Component
const NewStudent = withMessage(Student);
//Render

<NewStudent />