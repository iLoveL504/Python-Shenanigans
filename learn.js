const user = {
    name: 'sam',
    email: 'something@.com'
}

const { name, email } = user;
const { role = "user" } = user;

const newUser = {
  ...user,
  active: true
};

console.log(newUser)