var mocky = require('mocky');

mocky.createServer([{
// simple GET route without request body to match
  url: '/profile',
  method: 'get',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify({'nickname': 'test'})
  }
},
{
// simple GET route without request body to match
  url: '/profile_wait',
  method: 'get',
  headers: {'Content-type': 'text/json'},
  res: function(req, res, callback) {
    setTimeout(function() {
      callback(null, {
        status: 200,
        headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
        body: JSON.stringify({'nickname': 'test'})
      });
    }, 1000);
  }
},
{
// POST route with request body to match and respose with status, headers and body
  url: '/profile',
  method: 'post',
  req: '',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify({'status': 'ok'})
  }
},
{
// PUT route with dynamic response body
  url: '/profile',
  method: 'put',
  req: '',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify({'status': 'ok'})
  }
},
{
// DELETE route with dynamic response body
  url: '/profile',
  method: 'delete',
  req: '',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify({'status': 'ok'})
  }
},
{
  // POST route with request body to match and respose with status, headers and body
    url: '/login',
    method: 'post',
    req: '',
    headers: {'Content-type': 'text/json'},
    res: {
      status: 200,
      headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
      body: JSON.stringify({
        'userName': '瀬尾学',
        'dispPosition': 'SE',
        'sessionId': '1234567890',
      })
    }
  },
  {
  // simple GET route without request body to match
  url: '/myselfComments',
  method: 'get',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify(
      [
        {
          'showTitle': "<span class='text--primary'>瀬尾学</span> &mdash; 2020/05/30 10:14:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾理恵</span> &mdash; 今日は大阪の中華屋でのクレーム、お疲れ様！これからもたくさんクレームするのですか? XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'fromName': "瀬尾学",
          'fromJobTitle': "システムエンジニア",
          'fromTime': "2020/05/30 10:14:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/3.jpg',
          'toName': "瀬尾理恵",
          'comment': "今日は大阪の中華屋でのクレーム、お疲れ様！これからもたくさんクレームするのですか? XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾理恵</span> &mdash; 2020/05/30 10:15:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾学</span> &mdash; サービスが悪ければ当然ながらクレームしますよ。",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/3.jpg',
          'fromName': "瀬尾理恵",
          'fromJobTitle': "事務職員",
          'fromTime': "2020/05/30 10:15:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'toName': "瀬尾学",
          'comment': "サービスが悪ければ当然ながらクレームしますよ。"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾学</span> &mdash; 2020/05/30 10:16:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾理恵</span> &mdash; 承知しました。ほどほどにしてくださいね。",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'fromName': "瀬尾学",
          'fromJobTitle': "システムエンジニア",
          'fromTime': "2020/05/30 10:16:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/3.jpg',
          'toName': "瀬尾理恵",
          'comment': "承知しました。ほどほどにしてくださいね。"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾学</span> &mdash; 2020/05/30 10:30:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾愛実</span> &mdash; 世間はコロナで大変ですが、がんばって勉学に励んでください。",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'fromName': "瀬尾学",
          'fromJobTitle': "システムエンジニア",
          'fromTime': "2020/05/30 10:14:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/4.jpg',
          'toName': "瀬尾愛実",
          'comment': "世間はコロナで大変ですが、がんばって勉学に励んでください。"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾愛実</span> &mdash; 2020/05/30 10:31:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾学</span> &mdash; ありがとうございます。がんばります！！",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/4.jpg',
          'fromName': "瀬尾愛実",
          'fromJobTitle': "小学校教員",
          'fromTime': "2020/05/30 10:16:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'toName': "瀬尾学",
          'comment': "ありがとうございます。がんばります！！"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾愛佳</span> &mdash; 2020/05/30 11:30:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾学</span> &mdash; 世間はコロナで大変ですが、お仕事がんばってください！！",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/5.jpg',
          'fromName': "瀬尾愛佳",
          'fromJobTitle': "理学療法士",
          'fromTime': "2020/05/30 11:30:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'toName': "瀬尾学",
          'comment': "世間はコロナで大変ですが、お仕事がんばってください！！。"
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾学</span> &mdash; 2020/05/30 11:31:10",
          'showSubtitle': "<span class='text--primary'>to 瀬尾愛佳</span> &mdash; ありがとうございます!! がんばるぞ！！",
          'fromAvatar': 'https://cdn.vuetifyjs.com/images/lists/1.jpg',
          'fromName': "瀬尾学",
          'fromJobTitle': "システムエンジニア",
          'fromTime': "2020/05/30 11:31:10",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/5.jpg',
          'toName': "瀬尾愛佳",
          'comment': "ありがとうございます!! がんばるぞ！！"
        },
      ])
  }
},
{
  // simple GET route without request body to match
  url: '/members',
  method: 'get',
  headers: {'Content-type': 'text/json'},
  res: {
    status: 200,
    headers: {'Content-type': 'text/html', 'Access-Control-Allow-Origin': 'http://localhost:8080'},
    body: JSON.stringify(
      [
        {
          'showTitle': "<span class='text--primary'>瀬尾理恵</span>",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/3.jpg',
          'loginName': "r-seo@craft-smith.com",
          'userName': "瀬尾理恵",
          'dispPosition': "代表取締役社長",
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾愛実</span>",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/4.jpg',
          'loginName': "ma-seo@craft-smith.com",
          'userName': "瀬尾愛実",
          'dispPosition': "リハビリテーション幌向 所長",
        },
        {
          'showTitle': "<span class='text--primary'>瀬尾愛佳</span>",
          'toAvatar': 'https://cdn.vuetifyjs.com/images/lists/5.jpg',
          'loginName': "a-seo@craft-smith.com",
          'userName': "瀬尾愛佳",
          'dispPosition': "リハビリテーション幌向 理学療法士",
        },
        
      ])
  }
},
]).listen(4321);