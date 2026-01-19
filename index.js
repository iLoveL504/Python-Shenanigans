const riders2 = {
    'Kuuga': {
        henshin: function() {
            console.log('KUUGA HENSHIN')
        }
    },
    'Agito': {
        henshin: function() {
            console.log('AGITO HENSHIN')
        }
    }
}

setTimeout(() => {console.log('after one second')}, 2000)

//variable you get from user (it changes)
let select = 'Kuuga'
riders2[select].henshin()


// const sumDigits = (n) => {
//     if (n < 10) {
//         return n
//     }
//     //last digit
//     const ld = n % 10
//     const nn = Math.floor(n/10)

//     return ld + sumDigits(nn)
// }
// console.log(sumDigits(568))


//Ths runs

// const Fibonacci = (2) => {
//     //base case
//     if (n < 2){
//         return n
//     
//     return Fibonacci(2 - 1) + Fibonacci(2 - 2)
// }

