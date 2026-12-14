package k1pp;

import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

/**
 * The About and Support sections of Settings for apps built with plain views, the same words and links as the
 * Compose version and as tokens/support.json. A kit test fails if this file drifts from that file. Do not edit
 * this copy inside an app repo, change it in the kit and run sync.sh. See spec/settings.log.
 */
public final class K1Settings {

    /** The colors of the app's own theme, so the sections look at home in it. */
    public static final class Colors {
        final int ink, muted, accent, card;

        public Colors(int ink, int muted, int accent, int card) {
            this.ink = ink;
            this.muted = muted;
            this.accent = accent;
            this.card = card;
        }
    }

    private static final String OWNER = "k1monfared";

    private static final String[][] SUPPORT_LINKS = {
            {"Ko-fi", "One-time or monthly. No account needed.", "https://ko-fi.com/k1monfared"},
            {"GitHub Sponsors", "One-time or recurring, through GitHub.", "https://github.com/sponsors/k1monfared"},
            {"Patreon", "Ongoing monthly support.", "https://www.patreon.com/cw/k1monfared"},
    };

    private K1Settings() {}

    /** The app's name and version, where its source is and where to report a problem. */
    public static View about(Context context, String appName, String version, String repo, Colors colors) {
        LinearLayout box = column(context);
        box.addView(text(context, "About", 16, colors.accent, true));
        box.addView(text(context, appName, 16, colors.ink, false));
        box.addView(text(context, "Version " + version, 14, colors.muted, false));
        LinearLayout row = new LinearLayout(context);
        row.addView(button(context, "Source code", "https://github.com/" + OWNER + "/" + repo));
        row.addView(button(context, "Report an issue", "https://github.com/" + OWNER + "/" + repo + "/issues"));
        box.addView(row);
        return box;
    }

    /** One tappable card for each way to support the author, each opening its page in the browser. */
    public static View support(Context context, String appName, Colors colors) {
        LinearLayout box = column(context);
        box.addView(text(context, "Support " + appName, 16, colors.accent, true));
        TextView why = text(context, appName + " is free, with no ads or tracking. If it helps you, you can support "
                + "its development. Sharing it or reporting a bug helps too.", 13, colors.muted, false);
        box.addView(why);
        for (String[] link : SUPPORT_LINKS) box.addView(card(context, link, colors));
        return box;
    }

    private static View card(Context context, String[] link, Colors colors) {
        LinearLayout card = new LinearLayout(context);
        card.setGravity(Gravity.CENTER_VERTICAL);
        card.setPadding(dp(context, 16), dp(context, 12), dp(context, 16), dp(context, 12));
        GradientDrawable shape = new GradientDrawable();
        shape.setColor(colors.card);
        shape.setCornerRadius(dp(context, 14));
        card.setBackground(shape);

        LinearLayout words = new LinearLayout(context);
        words.setOrientation(LinearLayout.VERTICAL);
        TextView name = text(context, link[0], 15, colors.ink, false);
        name.setTypeface(Typeface.DEFAULT_BOLD);
        words.addView(name);
        words.addView(text(context, link[1], 13, colors.muted, false));
        card.addView(words, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        card.addView(text(context, "→", 18, colors.accent, false));

        card.setContentDescription(link[0] + ". " + link[1]);
        card.setFocusable(true);
        card.setOnClickListener(v -> open(context, link[2]));
        LinearLayout.LayoutParams place = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        place.topMargin = dp(context, 8);
        card.setLayoutParams(place);
        return card;
    }

    private static Button button(Context context, String label, String url) {
        Button b = new Button(context);
        b.setText(label);
        b.setAllCaps(false);
        b.setOnClickListener(v -> open(context, url));
        return b;
    }

    private static void open(Context context, String url) {
        try {
            context.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } catch (ActivityNotFoundException e) {
            // No browser installed, nothing to open.
        }
    }

    private static LinearLayout column(Context context) {
        LinearLayout box = new LinearLayout(context);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(context, 16), dp(context, 14), dp(context, 16), dp(context, 6));
        return box;
    }

    private static TextView text(Context context, String words, int size, int color, boolean heading) {
        TextView view = new TextView(context);
        view.setText(words);
        view.setTextSize(size);
        view.setTextColor(color);
        if (heading) view.setTypeface(Typeface.DEFAULT_BOLD);
        view.setPadding(0, dp(context, 4), 0, dp(context, 4));
        return view;
    }

    private static int dp(Context context, int value) {
        return Math.round(value * context.getResources().getDisplayMetrics().density);
    }
}
