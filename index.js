const express = require('express');
const cors = require('cors');

const authRouter = require('./routes/auth');
const policyRouter = require('./routes/policies');
const mypageRouter = require('./routes/mypage');

const app = express();
const PORT = 3000;


const allowedOrigins = [
    'http://localhost:3000',
    'https://2025fall41classteam3.vercel.app' // ← 이걸 반드시 추가!
];

app.use(cors({
    origin: function (origin, callback) {
        if (!origin || allowedOrigins.includes(origin)) {
            callback(null, true);
        } else {
            callback(new Error('CORS 차단됨: ' + origin));
        }
    },
    credentials: true
}));


app.use(express.json());

app.use((req, res, next) => {
  console.log(`[${new Date().toISOString()}] ${req.method} ${req.originalUrl}`);
  console.log(`Headers:`, req.headers);
  console.log(`Query:`, req.query);
  console.log(`Body:`, req.body);
  next();
});

app.use('/api/auth', authRouter);
app.use('/api/policies', policyRouter);
app.use('/api/mypage', mypageRouter);

app.listen(PORT, '0.0.0.0', () => {
  console.log(`Server on 0.0.0.0:${PORT}`);
});

